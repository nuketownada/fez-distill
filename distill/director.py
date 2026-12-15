"""The director: the teacher, thinking hard, writes a script of what a player says while building a piece in FEZ.

This is the higher-level view, as Josh built fez-xr's performance script: the director knows the whole piece and writes the
lines in order, each said aloud to the headset. Each line is then answered by another call that sees only what the headset
would send (the patch as it is by then, the chosen block, the line), never the script, so that the examples are exactly
what the trained model will be given.

The director has FEZ's manual, to know what FEZ can do, and the patch the piece starts from.
"""

import json
import re

import teacher

SYSTEM = """\
You write scripts for people playing FEZ, a small synthesiser programmed in a Forth-like language, by voice. The player \
wears a VR headset and says aloud what they want to hear; a machine changes the patch for them each time. FEZ's whole \
manual is below, so that you know what FEZ can do."""

ASK = """\
Write what one player says, line by line, while building a piece on FEZ.

The piece: {idea}.
The player: {player}.
It starts from this patch:
<patch>
{patch}
</patch>

Write {lines} lines, in the order they are said. Each is one thing said aloud to the headset after hearing the last change: \
what they want to hear, in their own words. They describe music and sound, not code, and do not name registers or words of \
FEZ's language unless that player would say them. Later lines build on what is already playing and may refer to it ("the \
bells", "that echo", "slower than that"). Everything asked must be something FEZ can do, by the manual. Do not build the \
familiar dance track part by part (a kick, then a bass, then chords, a lead and a riser).

Answer with the lines only, as a JSON list of strings in a fenced code block."""


def parse(text):
    """The lines from the director's answer: the JSON list in its first fenced block ([] if there is none or it is not one)."""
    m = re.search(r"```[A-Za-z]*\n(.*?)```", text, re.S)
    try:
        lines = json.loads(m.group(1)) if m else []
    except json.JSONDecodeError:
        return []
    return [line.strip() for line in lines if isinstance(line, str) and line.strip()] if isinstance(lines, list) else []


def script(client, theme, manual):
    """A script for a theme (themes.theme): its lines, what the director cost and how long it took."""
    ask = ASK.format(idea=theme["idea"], player=theme["player"], patch=theme["patch"].strip(), lines=theme["lines"])
    text, cost, seconds = teacher.ask(client, SYSTEM + "\n\n<manual>\n" + manual + "\n</manual>", ask, "high")
    return parse(text), cost, seconds
