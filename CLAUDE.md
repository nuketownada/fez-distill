# fez-distill

Training data for a small model that writes FEZ patch changes from a spoken request, and the scoring of what it learns. The
README says why and how; read it first, and fez-xr's `blocks/README.md`, where the patch writer and its evaluations live.

**Requirement: the code must be easily maintainable by humans, not just by agents**, as in FEZ and fez-xr:

- Plain, boring, well-commented Python. No clever tricks. Comments explain the why, for someone new to fine-tuning.
- One definition of each thing. The prompt, how an answer is read, how FEZ tries it, the cases and their checks are fez-xr's
  (`patchwriter.py`, `cases.py`, `fez-play`), taken through the flake, never copied here. If one needs to change, it changes
  in fez-xr, and this repository follows it with `nix flake update fez-xr`.
- Minimal libraries: Python's own, and Anthropic's SDK. Training happens elsewhere (Baseten Loops), not here.
- Write in plain sentences, in British spelling, as FEZ does.

## Rules for the data

- **No Claude in the data.** The requests, the answers and every judgement of which to keep come from open models (Kimi K3.1
  Pro and the like, through OpenRouter). Anthropic's terms do not allow training other models on Claude's answers, and Josh
  chose not to use Claude to filter them either (15 Dec 2026). Claude writes this code; it never writes or picks examples.
- **The test stays apart.** No request may be one of fez-xr's 27 cases or its performance, or close to one.
- **Every dataset says how it was made**: the FEZ and fez-xr commits, the teacher, its provider and effort, and what each
  step cost and took.
- **Spending.** The pilot may spend up to $25 before stopping to ask (Josh, 15 Dec 2026). Pin one provider (OpenRouter's
  `provider` setting), so the manual stays in its cache: a request that misses the cache costs about five times as much.

## Working together

Through git, as in fez-xr: a change is in nobody's hands until it is committed and pushed, so say which commit and whether it
is pushed. Credit Joshua Perry as co-author (`Co-Authored-By: Joshua Perry <josh@6bit.com>`). Say plainly what has been tried
and how; when Josh decides something, note it with the date: "(Josh, 15 Dec 2026)".
