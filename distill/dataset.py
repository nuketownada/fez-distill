"""The training set: the kept examples of one or more runs, split into training and validation.

    python3 distill/dataset.py data/pilot-2026-12-15 data/run-2026-12-15b      # writes training/train.jsonl and the rest

Validation takes whole scripts, every VALIDATION_EVERY-th, so that no line in it has a near twin in training: the lines of a
script build on each other ("slower than that"), and a model that had seen the line before would be marked better than it is.
The trained model is scored on fez-xr's cases in the end; validation only tells, during training, whether it is still learning
FEZ or has begun to learn these examples by heart.

Written to training/:
  train.jsonl, validation.jsonl   Baseten Loops' chat form, one example a line, as pilot.py wrote them
  dataset.md                      what went in: which runs, how many examples from how many scripts, and which FEZ
"""

import json
import os
import sys

VALIDATION_EVERY = 8          # every eighth script goes to validation: about one example in eight
OUT = "training"


def scripts_of(directory):
    """[(script number, [example, ...])] of a run, in order: each kept line's example, by its script (lines.jsonl)."""
    examples = [json.loads(x) for x in open(os.path.join(directory, "examples.jsonl"))]
    by_script = {}
    for line in map(json.loads, open(os.path.join(directory, "lines.jsonl"))):
        if "example" in line:
            by_script.setdefault(line["theme"], []).append(examples[line["example"] - 1])
    return sorted(by_script.items())


def build(directories, out=OUT):
    os.makedirs(out, exist_ok=True)
    train, validation, notes, n = [], [], [], 0
    for directory in directories:
        scripts = scripts_of(directory)
        for number, examples in scripts:
            (validation if n % VALIDATION_EVERY == VALIDATION_EVERY - 1 else train).extend(examples)
            n += 1
        notes.append(f"- `{directory}`: {sum(len(e) for _, e in scripts)} examples from {len(scripts)} scripts "
                     f"({open(os.path.join(directory, 'summary.md')).read().split(chr(10))[2].strip()})")
    for name, rows in (("train.jsonl", train), ("validation.jsonl", validation)):
        with open(os.path.join(out, name), "w") as f:
            f.writelines(json.dumps(r) + "\n" for r in rows)
    with open(os.path.join(out, "dataset.md"), "w") as f:
        f.write(f"# The training set\n\n{len(train)} examples to train on, {len(validation)} to validate with (every "
                f"{VALIDATION_EVERY}th script, whole), from {n} scripts:\n\n" + "\n".join(notes) + "\n")
    return len(train), len(validation)


if __name__ == "__main__":
    print("%d to train on, %d to validate with" % build(sys.argv[1:]))
