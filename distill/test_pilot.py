"""The pilot's steps against the real fez-play, with a pretend teacher (no model is asked): `nix flake check` runs it, or
`python3 distill/test_pilot.py` in `nix develop`."""

import json
import os
import sys
import tempfile
from types import SimpleNamespace as Obj

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cases  # noqa: E402
import director  # noqa: E402
import held_out  # noqa: E402
import judge  # noqa: E402
import patchwriter  # noqa: E402
import pilot  # noqa: E402
import review  # noqa: E402
import dataset  # noqa: E402

fails = 0


def check(ok, what):
    global fails
    if not ok:
        fails += 1
        print("FAIL:", what)


TEST_LINE = cases.CASES[0]["request"]
SCRIPT = ["turn the filter down a lot", TEST_LINE, "play C4 on every beat", "brighter", "wobble", "never asked"]
ANSWERS = {"turn the filter down a lot": ["Darker.\n```\nreg CUTOFF 7000\n```"],
           "play C4 on every beat": ["C4 each beat.\n```\npulser 0 on 1 rate 120\nreg BP0 1\nblock 0\n> C4 PITCH !\n> 1 GATE !\n```"],
           "brighter": ["Brighter?\n```\nreg CUTOFF 2000\n```", "Brighter.\n```\nreg CUTOFF 20000\n```"],
           # wobble: first an answer FEZ will not take, twice (FEZ's complaint goes back once), then one the verdict turns down
           "wobble": ["Bad.\n```\nreg NOSUCH 1\n```", "Bad again.\n```\nreg NOSUCH 2\n```", "Up.\n```\nreg CUTOFF 20000\n```"]}
VERDICTS = {"brighter": ["NO\nIt went darker.", "YES\nBrighter."], "wobble": ["NO\nNo wobble."]}


class Teacher:
    """A pretend teacher: tells the director's, the answers' and the verdict's requests apart by their system prompt."""
    def __init__(self):
        self.messages, self.asked = self, []

    def create(self, **request):
        system = request["system"][0]["text"]
        said = request["messages"][-1]["content"]
        self.asked.append(said)
        if system.startswith(director.SYSTEM):
            text = "```json\n" + json.dumps(SCRIPT) + "\n```"
        elif system.startswith(judge.SYSTEM):
            line = said.split('The player said: "', 1)[1].split('"', 1)[0]
            text = VERDICTS[line].pop(0) if line in VERDICTS else "YES\nIt does what was asked."
        else:
            first = request["messages"][0]["content"]     # (the request; after FEZ's complaint, the last is that)
            line = first.rsplit('The player said: "', 1)[1].rstrip('"')
            text = ANSWERS[line].pop(0)
        usage = Obj(input_tokens=1, output_tokens=1, cache_creation_input_tokens=0, cache_read_input_tokens=0)
        return Obj(stop_reason="end_turn", usage=usage, content=[Obj(type="text", text=text)])


# held_out: the test's own lines are too close; another is not
check(all(held_out.too_close(line) for line in held_out.test_lines()), "every line of the test is too close to itself")
check(not held_out.too_close("let the bells ring out longer, like a cathedral"), "a line of another piece is not")

# director: the lines from a fenced JSON list, nothing from anything else
check(director.parse('Here:\n```json\n["a", " b "]\n```') == ["a", "b"], "the director's lines")
check(director.parse("no list here") == [] and director.parse("```\n{\"a\": 1}\n```") == [], "no lines from anything else")

# a whole script, through the real fez-play
with tempfile.TemporaryDirectory() as out:
    run = pilot.Run(out, budget=25)
    theme = {"number": 0, "idea": "a test", "player": "a tester", "start": "blank", "patch": patchwriter.BLANK, "lines": 4}
    pilot.play_script(run, Teacher(), theme, "the manual")
    records = [json.loads(x) for x in open(os.path.join(out, "lines.jsonl"))]
    examples = [json.loads(x) for x in open(os.path.join(out, "examples.jsonl"))]
    check([r["outcome"] for r in records] == ["kept", "too close to the test", "kept", "kept at the second try",
                                              "the verdict found a fault"],
          "kept, passed over as the test's, kept, kept at the second try, and a line failed twice ends the script")
    check(len(examples) == 3 and run.kept == 3, "the three kept lines are the examples")
    first, second, third = examples
    check([m["role"] for m in first["messages"]] == ["system", "user", "assistant"]
          and first["messages"][0]["content"] == patchwriter.system_text(""), "each example: the instructions, without the manual")
    check(first["messages"][1]["content"] == patchwriter.request_text("turn the filter down a lot", patchwriter.BLANK, 0),
          "the request exactly as the headset words it")
    check("reg CUTOFF 7000" in second["messages"][1]["content"], "the next line starts from the patch the last one left")
    check(second["messages"][2]["content"].startswith("C4 each beat."), "the answer as the teacher wrote it")
    check(third["messages"][2]["content"].startswith("Brighter.") and records[3]["failed tries"] == ["the verdict: It went darker."],
          "at the second try, the second answer is the example, and why the first was not is kept")
    check("NOSUCH" in records[4]["why"] and "No wobble." in records[4]["why"], "both reasons are kept, FEZ's and the verdict's")

    # review: every answer the verdict saw, each in its setting, rebuilt from the run's files
    seen = review.items(out)
    check([(i["line"], i["kept"]) for i in seen] == [("turn the filter down a lot", True), ("play C4 on every beat", True),
                                                      ("brighter", True), ("wobble", False)],
          "the kept answers and the one the verdict turned down, in order (not the one FEZ would not take)")
    check(seen[0]["patch"] == patchwriter.BLANK and "reg CUTOFF 7000" in seen[1]["patch"], "each with the patch it started from")
    check(seen[3]["reason"] == "No wobble." and seen[3]["changes"] == "reg CUTOFF 20000\n", "a turned-down answer's changes and reason")
    page = open(review.write_review(out)).read()
    check(page.count("Your view:") == 4 and "turned down" in page and "What FEZ played:" in page, "review.md shows each one")

    # dataset: the kept examples, split by whole scripts (one script here: all of it to train on)
    pilot.summary(run)
    made = os.path.join(out, "training")
    check(dataset.build([out], made) == (3, 0), "three examples to train on, none to validate with from one script")
    check(open(os.path.join(made, "train.jsonl")).read().count("\n") == 3 and "3 examples" in open(os.path.join(made, "dataset.md")).read(),
          "written, with what went in")

# judge.account: what FEZ played, in words
before = patchwriter.play(patchwriter.BLANK, "")
after = patchwriter.play(patchwriter.BLANK, "pulser 0 on 1 rate 120\nreg BP0 1\nreg CUTOFF 7000\nblock 0\n> C4 PITCH !\n> 1 GATE !\n")
said = judge.account(after, before)
check("P0 at 120 a minute" in said and "C4" in said and "CUTOFF" in said, "the account names the pulser, the notes and the settings")
drone = patchwriter.play(patchwriter.BLANK, "reg RUN 0\nblock 0\n> A2 PITCH !\n> 32767 LPG !\n")
check("LPG 0 to 32767" in judge.account(drone, before), "a block run once, with no pulser, shows in what it set")
check(judge.note_name(15360) == "C4" and judge.note_name(15360 + 256 * 13) == "C#5", "note names as FEZ's pitches")

print(f"{fails} pilot test(s) failed" if fails else "pilot tests ok")
sys.exit(1 if fails else 0)
