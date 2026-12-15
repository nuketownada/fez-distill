# fez-distill

Training data for a small model that changes a [FEZ](https://github.com/jonphilpott/fez) patch when the player says what they
want to hear, so that FEZ by voice ([fez-xr](https://github.com/nuketownada/fez-xr), `nix run .#talk`) could run on the
player's own computer instead of through Anthropic's API.

## Why

In fez-xr each request carries FEZ's whole manual, about 44,000 tokens, and Claude Opus writes the changes in about 1.5 s,
right 81 times in 81 (fez-xr's `blocks/README.md`). Open models that fit on one graphics card were far from that on 14 Dec
2026: Qwen3.6-35B-A3B on a 12 GB RTX 4000 Ada got 18 of 27 with thinking, at about a minute a request, and 14 without. Their
mistakes were about FEZ, not music: the stack, labels, registers that keep their value. That is what fine-tuning teaches
well, and a model that has learnt FEZ needs no manual in its prompt, which makes each request short and quick.

A large open model writes the examples, since Anthropic's terms do not allow training other models on Claude's answers. Kimi
K3.1 Pro was right 77 times in 81 at low effort, 78 at high, for about 1.5 cents an answer (fez-xr's `blocks/README.md`).

## How

1. **Requests** like the headset's: the whole patch, the block chosen, any changes on show, the last few requests, and what
   the player said. They start from FEZ's own example patches (`fez-play --example N`), the blank patch, and the patches
   earlier answers leave, and cover what FEZ can do: scales, rhythm, sound, routes, the devices, corrections and follow-ups,
   and words that speech recognition misheard. None is like fez-xr's 27 cases or its performance, which stay the test.
2. **Answers** from the teacher, each request answered twice. An answer is kept only if FEZ takes it and runs it without a
   fault, both answers play the same, and the teacher, asked again with what FEZ played, finds nothing wrong with it.
3. **The dataset**: Baseten Loops' chat JSONL, with a short system prompt and no manual. A pilot of about 100 kept examples
   first, to learn what a kept example costs and how many are kept; then about 2,000.
4. **Training** with Baseten Loops (LoRA): Qwen3.6-35B-A3B first, as it has a measured baseline on that card; then Qwen3.5-4B,
   which writes about 70 tokens a second there.
5. **Scoring** the result on fez-xr's cases and performance, without the manual, on the same card and server as the
   baseline.

What each step costs, in money and time, is written down with its results: that is half of what this is for.

## Running it

    nix develop              # Python with Anthropic's SDK, fez-xr's patch writer and cases, fez-play, FEZ's manual
    nix flake check          # the tests (no model is asked)

The models are asked through OpenRouter: `ANTHROPIC_BASE_URL=https://openrouter.ai/api` and an OpenRouter key in
`ANTHROPIC_API_KEY`.

## Status

**The training set (15 Dec 2026, `training/`)**: 100 examples, 89 to train on and 11 to validate with, from the pilot and a
second run (`data/run-2026-12-15b/`: 8 scripts, 35 kept of 40 lines, $2.73, 7.8 cents a kept example), whose verdicts were
shown the fuller account of what FEZ played. Of its 5 lines turned down, each for a fault FEZ played plainly: a block too
long for FEZ (130 slots of 128), a pulser never wired to its block, notes silenced where softer was asked for. Each run has a
`review.md` for a person to mark. All the data so far cost about $8.90, of the $25 the pilot was given.


**The pilot (15 Dec 2026, `data/pilot-2026-12-15/`)**: 12 scripts, 93 lines written, 70 tried, **65 kept**, for $4.02 (6.2
cents a kept example) in 46 minutes. Kimi K3.1 Pro on BaseTen: the director and the verdicts at high effort, the answers at
low.

| step | cost | time asking |
|---|---|---|
| director (12 scripts) | $0.71 | 5 min |
| answers | $1.38 | 13 min |
| verdicts | $1.93 | 29 min |

- FEZ took every answer (its complaint goes back once, inside the answer); **the verdict turned down 5 lines**, each for a
  real fault it could name from what FEZ played: a Lorenz route that moved no pitch (all 29 notes C4), a bell that sounded
  once, a last note that rose where it was to sag, an arpeggio at half the tempo asked for, and notes that never played. Two
  more lines were kept at the second try. A line turned down twice ends its script, so 23 lines were never tried.
- None of the lines came close to the test's: the director, told to stay off the dance-track build, did.
- An answer read the manual from the cache 65 times in 66, at 1.6 cents; the one that did not cost 9.1 cents. 39 of the 66
  went through Josh's own Baseten key, the rest through OpenRouter's credits.
- **The verdict is the dearest step**, half the money and most of the time. At this rate 2,000 examples would cost about
  $125; OpenRouter's batches (about half price) and a cheaper verdict could bring that down.
- **Not yet known: how often the verdict passes an answer that is wrong.** It has only been seen to turn down wrong ones.
- **A verdict at low effort** (`rejudge.py`, `rejudge-low.jsonl`) agreed with the high one on 71 of the 75 answers, but would
  have kept 3 of the 10 the high one turned down, at least two of them plainly wrong (an arpeggio at half the tempo asked for,
  which it called 150 BPM; a line after which no note sounded). It cost $1.25 to the high one's $1.93: most of a verdict's
  cost is reading the manual from the cache, whatever the effort. So the verdict stays at high effort; batches are the way to
  save.
- **What the verdict is shown** missed what a block set as it played when no pulser ran it (a drone opened by a block run once
  with RUN): fez-play notes a moment only when a pulser fires or a note starts. 24 of the 75 answers set something so. The
  account (judge.account) now adds the settings the patch ends with; the pilot's verdicts were made without it, review.md
  shows it.
