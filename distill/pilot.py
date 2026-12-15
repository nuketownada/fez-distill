"""The pilot: scripts from the director, each line answered and judged, the kept ones written as training examples, and what
it all cost.

    python3 distill/pilot.py --scripts 20 --budget 25        # in `nix develop`, with OpenRouter's address and a key set

For each theme (themes.py), in order:
  1) the director writes a script: what a player says, line by line, building a piece (director.py)
  2) each line in turn, from the patch the last kept line left (the script's start patch for the first):
       a) a line too like the test's is passed over (held_out.py); the chain goes on from the same patch
       b) the teacher answers it twice, as the headset would ask (teacher.answer); FEZ must take both (they compile, and no
          block faults when it runs)
       c) the two must play alike, and the teacher, shown what FEZ played, must find nothing wrong (judge.py)
       d) kept: the first answer is a training example, and the patch it leaves is where the next line starts
     A line that fails b) or c) ends its script there: the lines after it were written for a piece that went another way.
  3) stop when the budget is spent (checked before each request, so it may go over by one request's cost).

Written to the output directory (data/pilot-DATE by default), as it goes:
  examples.jsonl   the training examples, in Baseten Loops' chat form (system, user, assistant), one a line
  lines.jsonl      every line, kept or not, with why, what it cost and took, and for a kept one its example's number
  scripts.jsonl    each script as the director wrote it
  summary.md       how many were kept at each step, what each step cost and took, and which FEZ, fez-xr and teacher
"""

import argparse
import json
import os
import time

import director
import held_out
import judge
import patchwriter
import starts
import teacher
import themes


def taken(result):
    """Why FEZ will not have an answer (write_changes's result), or None if it takes it."""
    if result["changes"] is None:
        return "no changes in the answer"
    if result["changes"] == "":
        return "the answer changes nothing"
    return patchwriter.refusal_from_fez(result["played"])


def example(line, patch, chosen, result):
    """A training example: the system prompt (fez-xr's instructions, without the manual: the trained model is to know FEZ
    itself), the request exactly as the headset words it, and the teacher's answer as it wrote it."""
    return {"messages": [{"role": "system", "content": patchwriter.INSTRUCTIONS},
                         {"role": "user", "content": patchwriter.request_text(line, patch, chosen)},
                         {"role": "assistant", "content": result["answer"]}]}


class Run:
    """The output files, and the running totals for the summary."""

    def __init__(self, out, budget):
        os.makedirs(out, exist_ok=True)
        self.out, self.budget, self.began = out, budget, time.monotonic()
        self.spent = {"director": 0.0, "answers": 0.0, "verdicts": 0.0}
        self.seconds = {"director": 0.0, "answers": 0.0, "verdicts": 0.0}
        self.outcomes, self.kept, self.scripts = {}, 0, 0

    def spend(self, step, cost, seconds):
        self.spent[step] += cost
        self.seconds[step] += seconds

    def over(self):
        return sum(self.spent.values()) >= self.budget

    def write(self, name, record):
        with open(os.path.join(self.out, name), "a") as f:
            f.write(json.dumps(record) + "\n")

    def line(self, record, outcome):
        self.outcomes[outcome] = self.outcomes.get(outcome, 0) + 1
        self.write("lines.jsonl", {**record, "outcome": outcome})


def play_script(run, client, theme, manual):
    """Steps 1 and 2 for one theme."""
    lines, cost, seconds = director.script(client, theme, manual)
    run.spend("director", cost, seconds)
    run.scripts += 1
    run.write("scripts.jsonl", {"theme": {k: v for k, v in theme.items() if k != "patch"}, "lines": lines, "cost": cost,
                                "seconds": round(seconds, 1), "when": teacher.stamp()})
    patch, chosen = theme["patch"], 0
    for step, line in enumerate(lines):
        if run.over():
            return
        record = {"theme": theme["number"], "step": step, "line": line}
        share, test = held_out.closest(line)
        if share >= held_out.TOO_CLOSE:
            run.line({**record, "why": f"{share:.0%} of its words are the test's: {test}"}, "too close to the test")
            continue
        before = patchwriter.play(patch, "")
        answers, why = [], None
        for _ in range(2):
            result = teacher.answer(client, line, patch, chosen, manual)
            run.spend("answers", result["usage"]["cost"], result["seconds"])
            answers.append(result)
            why = taken(result)
            if why:
                break
        if why:
            run.line({**record, "why": why, "answers": [a["answer"] for a in answers]}, "FEZ would not take it")
            return
        same, differ = judge.alike(answers[0], answers[1], before)
        if not same:
            run.line({**record, "why": f"the two answers differ in {differ}", "answers": [a["answer"] for a in answers]},
                     "the two answers differ")
            return
        good, reason, cost, seconds = judge.verdict(client, line, patch, answers[0], before, manual)
        run.spend("verdicts", cost, seconds)
        if not good:
            run.line({**record, "why": reason, "answers": [answers[0]["answer"]]}, "the verdict found a fault")
            return
        run.write("examples.jsonl", example(line, patch, chosen, answers[0]))
        run.kept += 1
        run.line({**record, "why": reason, "example": run.kept, "attempts": answers[0]["attempts"]}, "kept")
        changed = answers[0]["played"].get("changed") or []
        patch, chosen = answers[0]["played"]["patch"], (changed[0] if changed else chosen)


def summary(run):
    total = sum(run.spent.values())
    lines = [f"# Pilot, {teacher.stamp()}", "",
             f"FEZ {os.environ.get('FEZ_REV', '?')[:7]}, fez-xr {os.environ.get('FEZ_XR_REV', '?')[:7]}; teacher "
             f"{teacher.MODEL} on {teacher.PROVIDER} (director and verdicts at high effort, answers at low).", "",
             f"{run.scripts} scripts, {sum(run.outcomes.values())} lines, **{run.kept} kept**; "
             f"${total:.2f} in all, {'$%.3f' % (total / run.kept) if run.kept else 'nothing'} a kept example; "
             f"{(time.monotonic() - run.began) / 60:.0f} minutes.", "",
             "| what became of a line | lines |", "|---|---|"]
    lines += [f"| {k} | {v} |" for k, v in sorted(run.outcomes.items(), key=lambda x: -x[1])]
    lines += ["", "| step | cost | time asking |", "|---|---|---|"]
    lines += [f"| {k} | ${v:.2f} | {run.seconds[k] / 60:.1f} min |" for k, v in run.spent.items()]
    with open(os.path.join(run.out, "summary.md"), "w") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))


def main():
    ap = argparse.ArgumentParser(description="Make training examples: scripts, answers, judgements.")
    ap.add_argument("--scripts", type=int, default=20, help="how many scripts (themes) to try")
    ap.add_argument("--first", type=int, default=0, help="the first theme's number (themes.theme)")
    ap.add_argument("--budget", type=float, default=25.0, help="dollars: stop once this much is spent")
    ap.add_argument("--out", default=os.path.join("data", "pilot-" + time.strftime("%Y-%m-%d-%H%M")))
    a = ap.parse_args()
    manual = patchwriter.manual_text(os.environ["FEZ_MANUAL"])
    client, all_starts = teacher.client(), starts.all_starts()
    run = Run(a.out, a.budget)
    for n in range(a.first, a.first + a.scripts):
        if run.over():
            break
        play_script(run, client, themes.theme(n, all_starts), manual)
        print(f"theme {n}: {run.kept} kept so far, ${sum(run.spent.values()):.2f} spent", flush=True)
    summary(run)


if __name__ == "__main__":
    main()
