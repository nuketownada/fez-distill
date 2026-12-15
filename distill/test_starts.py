"""starts.py against the real fez-play: `nix flake check` runs it, or `python3 distill/test_starts.py` in `nix develop`."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import patchwriter  # noqa: E402
import starts  # noqa: E402

fails = 0


def check(ok, what):
    global fails
    if not ok:
        fails += 1
        print("FAIL:", what)


found = starts.all_starts()
check(found[0] == ("blank", patchwriter.BLANK), "the blank patch comes first")
check(len(found) == starts.example_count() + 1 and starts.example_count() >= 1, "then every one of FEZ's examples")
check(all(patch.startswith(patchwriter.PATCH_HEADER + "\n") for _, patch in found), "each in patch-file form, as fez-xr writes one")
check(starts.example(starts.example_count() + 1) is None, "none past the last")
check(all(patchwriter.play(patch, "", 1)["ok"] for _, patch in found), "FEZ reads and plays each one")

print(f"{fails} starts test(s) failed" if fails else "starts tests ok")
sys.exit(1 if fails else 0)
