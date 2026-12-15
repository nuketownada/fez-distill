"""Judge a run's answers again at another effort, and compare with the verdicts it had.

    python3 distill/rejudge.py data/pilot-2026-12-15 --effort low     # in `nix develop`, with OpenRouter's address and a key

The verdict at high effort was half of the pilot's cost and most of its time. If a cheaper one agrees with it nearly always,
the data costs far less. This asks the teacher again, at --effort, about every answer the verdict saw (review.items), each
in its setting, and writes rejudge-EFFORT.jsonl and a table of where the two agree.
"""

import argparse
import json
import os
import statistics

import judge
import patchwriter
import review
import teacher


def main():
    ap = argparse.ArgumentParser(description="Judge a run's answers again, at another effort.")
    ap.add_argument("directory")
    ap.add_argument("--effort", default="low")
    a = ap.parse_args()
    manual = patchwriter.manual_text(os.environ["FEZ_MANUAL"])
    client = teacher.client()
    rows = []
    for item in review.items(a.directory):
        before = patchwriter.play(item["patch"], "")
        result = {"changes": item["changes"], "played": patchwriter.play(item["patch"], item["changes"] or "")}
        good, reason, cost, seconds = judge.verdict(client, item["line"], item["patch"], result, before, manual, a.effort)
        rows.append({"theme": item["theme"], "step": item["step"], "kept before": item["kept"], "kept now": good,
                     "reason": reason, "cost": cost, "seconds": round(seconds, 1)})
        print(f"{item['theme']}.{item['step']}: high {'yes' if item['kept'] else 'no '}, {a.effort} {'yes' if good else 'no '}  "
              f"{reason[:100]}", flush=True)
    with open(os.path.join(a.directory, f"rejudge-{a.effort}.jsonl"), "w") as f:
        f.writelines(json.dumps(r) + "\n" for r in rows)
    count = {(b, n): sum(1 for r in rows if r["kept before"] == b and r["kept now"] == n) for b in (True, False) for n in (True, False)}
    print(f"\n| at high effort | {a.effort}: yes | {a.effort}: no |\n|---|---|---|")
    print(f"| yes | {count[True, True]} | {count[True, False]} |\n| no | {count[False, True]} | {count[False, False]} |")
    print(f"\n{len(rows)} answers judged at {a.effort}: ${sum(r['cost'] for r in rows):.2f}, "
          f"median {statistics.median(r['seconds'] for r in rows):.1f} s a verdict.")


if __name__ == "__main__":
    main()
