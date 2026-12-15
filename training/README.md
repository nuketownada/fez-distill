# Training

Fine-tuning a model on the training set with Baseten Loops, and bringing it home to Signi. Not yet done: written on 15 Dec
2026, while Baseten considered Josh's request for training access (Qwen3.6-35B-A3B, SFT, sequence length 8192, one run at a
time).

## 1. The training set

    nix develop -c python3 distill/dataset.py data/pilot-2026-12-15 data/run-2026-12-15b

writes `train.jsonl`, `validation.jsonl` and `dataset.md` (what went in) here.

## 2. Training

Baseten's tools (the `baseten-loops-cookbook` package) need Python 3.12 or later and are installed with uv, here only, away
from the rest of this repository, which needs none of them. The Baseten key goes in `BASETEN_API_KEY` (or a `.env` file
here, never committed).

    cd training
    uv init --python 3.12 . && uv add baseten-loops-cookbook
    uv run loops check sft.toml          # renders every example, starts nothing: run this first
    uv run loops run sft.toml            # starts the (billed) training run; run.json in its directory has its id

`sft.toml` says why each setting is as it is.

## 3. Bringing it home

The checkpoint is a LoRA adapter (`baseten loops checkpoint files --checkpoint-id ID --output json` lists its files, each a
short-lived link). llama.cpp's `convert_lora_to_gguf.py` makes it a GGUF file that llama-server loads beside the base model
(`--lora adapter.gguf`), the base being the same Qwen3.6-35B-A3B GGUF as the baseline's. Not yet tried: Loops does not say
which layers its adapter covers, and Qwen3.6-35B-A3B is a mixture of experts.

## 4. Scoring

The trained model is scored as the baseline was, on Signi, without the manual, as it was trained:

    # in fez-xr: nix develop .#blocks, llama-server with the base model and --lora
    ANTHROPIC_BASE_URL=http://localhost:8080 ANTHROPIC_API_KEY=local python3 blocks/eval.py --models qwen::quick --no-manual

and the untrained model the same way first, for the "before" that is fair to it: **5 of 27** (15 Dec 2026; fez-xr's
`blocks/results/2026-12-15-0320.md`), mostly words FEZ does not have (IF, RAND, ADD, PULSE). With the manual and thinking it
got 18, at about a minute a request; Opus, with the manual, 81 of 81 over three trials.
