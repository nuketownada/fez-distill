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

Set up on 15 Dec 2026; nothing generated yet.
