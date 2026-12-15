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

fails = 0


def check(ok, what):
    global fails
    if not ok:
        fails += 1
        print("FAIL:", what)


TEST_LINE = cases.CASES[0]["request"]
SCRIPT = ["turn the filter down a lot", TEST_LINE, "play C4 on every beat", "wobble"]
ANSWERS = {"turn the filter down a lot": ["Darker.\n```\nreg CUTOFF 7000\n```"] * 2,
           "play C4 on every beat": ["C4 each beat.\n```\npulser 0 on 1 rate 120\nreg BP0 1\nblock 0\n> C4 PITCH !\n> 1 GATE !\n```"] * 2,
           "wobble": ["Down.\n```\nreg CUTOFF 3000\n```", "Up.\n```\nreg CUTOFF 20000\n```"]}   # (two that do not play alike)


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
            text = "YES\nIt does what was asked."
        else:
            line = said.rsplit('The player said: "', 1)[1].rstrip('"')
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
    check([r["outcome"] for r in records] == ["kept", "too close to the test", "kept", "the two answers differ"],
          "kept, passed over as the test's, kept, and the two answers that differ end the script")
    check(len(examples) == 2 and run.kept == 2, "the two kept lines are the examples")
    first, second = examples
    check([m["role"] for m in first["messages"]] == ["system", "user", "assistant"]
          and first["messages"][0]["content"] == patchwriter.INSTRUCTIONS, "each example: the instructions, without the manual")
    check(first["messages"][1]["content"] == patchwriter.request_text("turn the filter down a lot", patchwriter.BLANK, 0),
          "the request exactly as the headset words it")
    check("reg CUTOFF 7000" in second["messages"][1]["content"], "the next line starts from the patch the last one left")
    check(second["messages"][2]["content"].startswith("C4 each beat."), "the answer as the teacher wrote it")
    check("CUTOFF" in records[3]["why"] or "settings" in records[3]["why"], "what differs is said")

# judge.account: what FEZ played, in words
before = patchwriter.play(patchwriter.BLANK, "")
after = patchwriter.play(patchwriter.BLANK, "pulser 0 on 1 rate 120\nreg BP0 1\nreg CUTOFF 7000\nblock 0\n> C4 PITCH !\n> 1 GATE !\n")
said = judge.account(after, before)
check("P0 at 120 a minute" in said and "C4" in said and "CUTOFF" in said, "the account names the pulser, the notes and the settings")
check(judge.note_name(15360) == "C4" and judge.note_name(15360 + 256 * 13) == "C#5", "note names as FEZ's pitches")

print(f"{fails} pilot test(s) failed" if fails else "pilot tests ok")
sys.exit(1 if fails else 0)
