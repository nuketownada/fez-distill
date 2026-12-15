"""A run's answers, each in the setting it was given, for a person to read and for judging again.

    python3 distill/review.py data/pilot-2026-12-15        # writes review.md there

The verdict has only been seen to turn down answers that were wrong; how often it lets a wrong one through is for a person to
find out, by reading what was kept (Claude does not judge the examples: CLAUDE.md). review.md shows, for every answer the
verdict saw, kept or not: what the player said, the changes, what FEZ played with them (in words, as the verdict was shown it),
the verdict's reason, and the patch before, folded away. (What FEZ played is judge.account as it is now, which may show more
than the verdict was shown when the run was made: the pilot's verdicts did not see what the code set as it played.)

items() rebuilds each answer's setting from a run's files: the patch each line started from is the script's start patch, then
the patch each kept answer left, as pilot.py went. rejudge.py uses it too.
"""

import json
import os
import re
import sys

import judge
import patchwriter
import starts
import themes


def read(directory, name):
    with open(os.path.join(directory, name)) as f:
        return [json.loads(line) for line in f]


def chosen_in(request):
    """The chosen block, from a request as patchwriter.request_text words it."""
    return int(re.search(r"The player has block (\d+) chosen", request).group(1))


def items(directory):
    """Every answer the verdict saw, in order: {theme, step, line, patch, chosen, answer, changes, kept, reason}."""
    lines, examples = read(directory, "lines.jsonl"), read(directory, "examples.jsonl")
    scripts = {s["theme"]["number"]: s for s in read(directory, "scripts.jsonl")}
    all_starts = starts.all_starts()
    out, patch, chosen, theme = [], None, 0, None
    for record in lines:
        if record["theme"] != theme:                              # a new script: its start patch
            theme = record["theme"]
            start = themes.theme(theme, all_starts)
            assert start["start"] == scripts[theme]["theme"]["start"], "the starts are not the run's: another FEZ?"
            patch, chosen = start["patch"], 0
        base = {"theme": theme, "step": record["step"], "line": record["line"], "patch": patch}
        if record["outcome"].startswith("kept"):
            example = examples[record["example"] - 1]["messages"]
            chosen = chosen_in(example[1]["content"])
            answer = example[2]["content"]
            changes = patchwriter.parse_answer(answer)[1]
            out.append({**base, "chosen": chosen, "answer": answer, "changes": changes, "kept": True, "reason": record["why"]})
            patch = patchwriter.play(patch, changes)["patch"]     # where the next line starts
        elif "answers" in record:                                 # turned down: each answer tried, with the verdict's reason
            reasons = record["why"].split(" / ")
            for answer, reason in zip(record["answers"], reasons):
                if not reason.startswith("the verdict: "):        # FEZ would not take it: nothing played, no verdict seen
                    continue
                out.append({**base, "chosen": chosen, "answer": answer, "changes": patchwriter.parse_answer(answer)[1],
                            "kept": False, "reason": reason.removeprefix("the verdict: ")})
    return out


def write_review(directory):
    parts = [f"# Review of {os.path.basename(os.path.normpath(directory))}", "",
             "Every answer the verdict saw, kept or turned down. For each: is it what the player asked for? Mark it right, "
             "wrong or unsure on the line provided; a wrong one marked kept is the verdict letting a mistake through. What FEZ "
             "played is described as the code describes it now, which for runs before 15 Dec 2026 is more than the verdict saw "
             "(it was not shown what the code set as it played).", ""]
    for n, item in enumerate(items(directory), 1):
        before = patchwriter.play(item["patch"], "")
        played = patchwriter.play(item["patch"], item["changes"] or "")
        parts += [f"## {n}. script {item['theme']}, line {item['step'] + 1}: {'kept' if item['kept'] else 'turned down'}", "",
                  f"> {item['line']}", "", item["answer"].strip(), "", "What FEZ played:", "",
                  "\n".join("    " + x for x in judge.account(played, before).split("\n")), "",
                  f"The verdict: {item['reason']}", "", "Your view: right / wrong / unsure", "",
                  "<details><summary>The patch before</summary>", "", "```", item["patch"].strip(), "```", "", "</details>", ""]
    path = os.path.join(directory, "review.md")
    with open(path, "w") as f:
        f.write("\n".join(parts))
    return path


if __name__ == "__main__":
    print(write_review(sys.argv[1]))
