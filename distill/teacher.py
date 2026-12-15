"""The teacher: the open model that writes the scripts, answers the requests and judges the answers, and how it is asked.

It is asked through OpenRouter's Anthropic-style API (ANTHROPIC_BASE_URL=https://openrouter.ai/api, an OpenRouter key in
ANTHROPIC_API_KEY), with fez-xr's patchwriter.ask_model, which tries again when the service is busy and keeps the waits out
of the times. One provider is asked for every request, so that the manual, which is most of every request, stays in its
cache: a request that misses the cache costs about five times as much (fez-xr's blocks/README.md).

Kimi K3.1 Pro on BaseTen's fp8 build: right 77 times in 81 at low effort and 78 at high, on fez-xr's cases, for about 1.5
cents an answer (14 Dec 2026); BaseTen, as it is the quickest to answer and Josh has his own key there (15 Dec 2026).
"""

import time

import anthropic

import patchwriter

MODEL = "moonshotai/kimi-k3.1-pro"
PROVIDER = "baseten/fp8"
BUSY_TRIES = 8                            # how many more times a busy provider is asked (with one pinned, nowhere else to go)


def client():
    """An Anthropic client with the SDK's own retries off: patchwriter.ask_model does the trying again."""
    return anthropic.Anthropic(max_retries=0)


def options():
    """What every request adds to the API's: OpenRouter is to ask PROVIDER only, with no fallback."""
    return {"extra_body": {"provider": {"order": [PROVIDER], "allow_fallbacks": False}}}


def ask(client, system, user, effort):
    """One question to the teacher, outside patchwriter.write_changes (the director's and the judge's): the text of its
    answer, what it cost (dollars, as OpenRouter reports it) and how long the request that answered took."""
    asked = dict(model=MODEL, max_tokens=16000, messages=[{"role": "user", "content": user}],
                 system=[{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}],
                 output_config={"effort": effort})
    response, seconds, _, _, _ = patchwriter.ask_model(client, asked, options(), BUSY_TRIES, lambda: False)
    text = "".join(b.text for b in response.content if b.type == "text")
    return text, patchwriter.reported_cost(response.usage) or 0.0, seconds


def answer(client, request, patch, chosen, manual):
    """The teacher's changes for one request, exactly as the headset asks (patchwriter.write_changes, low effort): FEZ's
    complaint goes back once, as in the headset."""
    return patchwriter.write_changes(client, request, patch, chosen, model=MODEL, effort="low", manual=manual,
                                     options=options(), busy_tries=BUSY_TRIES)


def stamp():
    """When, for the records."""
    return time.strftime("%Y-%m-%d %H:%M:%S")
