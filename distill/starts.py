"""The patches that requests start from.

A request in the headset is about the patch that is playing, so every example is a patch and a request about it. These are
where the patches come from:

  the blank patch     patchwriter.BLANK: every pulser off, no code, as the player starts with nothing ("four on the floor
                      kick at 138" writes the whole part)
  FEZ's examples      the patches FEZ ships (Tide Pools, Lorenz Walk ...), as fez-play --example N gives them, in patch-file
                      form (fez-xr's blocks/fez_play.c)

Patches that earlier answers leave behind come later, from the requests themselves (a chain of requests, as the performance
in fez-xr's cases.py builds a song from nothing).

fez-xr's cases start from patches of their own (cases.py: GLASS_BELLS, ACID ...). Those are part of the test, so none is used
here.
"""

import json
import os
import subprocess

import patchwriter          # fez-xr's blocks/patchwriter.py, on PYTHONPATH (the flake sets it)


def example(n):
    """FEZ's own example patch n (1 to example_count()), as a patch file. None past the last."""
    run = subprocess.run([patchwriter.CHECKER, "--seconds", "0", "--example", str(n)], capture_output=True, text=True)
    if run.returncode != 0:
        return None
    return json.loads(run.stdout)["patch"]


def example_count():
    """How many examples this FEZ has: fez-play says, when asked for one past the end ("the examples are 1 to 13")."""
    run = subprocess.run([patchwriter.CHECKER, "--example", "100000"], capture_output=True, text=True)
    return int(run.stderr.split()[-1])


def all_starts():
    """[(name, patch text)]: the blank patch, then FEZ's examples in FEZ's order."""
    starts = [("blank", patchwriter.BLANK)]
    for n in range(1, example_count() + 1):
        patch = example(n)
        name = patch.split("\n")[1].removeprefix("name ").strip()
        starts.append((f"example {n}: {name}", patch))
    return starts


if __name__ == "__main__":
    for name, patch in all_starts():
        print(f"{name:40} {len(patch):5} characters, {patch.count(chr(10) + 'block ')} blocks of code")
    print(f"(FEZ {os.environ.get('FEZ_REV', '?')[:7]})")
