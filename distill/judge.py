"""Which answers are kept: the two answers to a line must play alike, and the teacher, shown what FEZ played, must find
nothing wrong.

FEZ itself has already said whether an answer can be taken (it compiles, it is a patch, no block faults when it runs: in
patchwriter.write_changes). What it cannot say is whether the music is what was asked for, and that is where the open
models' mistakes were (fez-xr's blocks/README.md: a climb a semitone high, a kick whose pitch rises). Two checks for that:

  alike      the teacher answers each line twice; both must play alike, by a rough sketch of what is heard (which pulsers
             run and how fast, the routes and which way they go, how many notes, which pitch classes in which octaves,
             which registers moved and which way). Two right answers can differ in their code but should play alike; a
             mistake the teacher makes once in a while seldom comes out the same twice.
  verdict    the teacher again, thinking hard and given what FEZ played in words, looks for a reason the answer is wrong.

What FEZ played comes from fez-play, read with fez-xr's cases.Playing, the same reading its checks use.
"""

import math

import cases                  # fez-xr's blocks/cases.py
import teacher

NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]


def note_name(pitch):
    """FEZ's 8.8 pitch (256 to a semitone, C4 = 15360) as a note name: 15360 is C4."""
    semitone = round(pitch / cases.SEMITONE)
    return f"{NAMES[semitone % 12]}{semitone // 12 - 1}"


def moved(playing, before):
    """{register: (before, after)} for every register the changes set to something else (as the patch starts)."""
    return {k: (before.start.get(k), v) for k, v in playing.start.items() if before.start.get(k) != v}


def account(report, before_report):
    """What FEZ played with the changes, in words, for the verdict and the records."""
    p, b = cases.Playing(report), cases.Playing(before_report)
    on = [f"P{i} at {rate} a minute" for i, (is_on, rate) in enumerate(p.pulsers) if is_on]
    lines = [f"Pulsers running: {', '.join(on) or 'none'}."]
    pitches = p.pitches()
    if pitches:
        counts = {}
        for pitch in pitches:
            counts[note_name(pitch)] = counts.get(note_name(pitch), 0) + 1
        common = ", ".join(f"{n} x{c}" for n, c in sorted(counts.items(), key=lambda x: -x[1])[:10])
        lines.append(f"Main voice: {len(pitches)} notes in {cases.SECONDS} seconds, from {note_name(min(pitches))} to "
                     f"{note_name(max(pitches))}; first notes {' '.join(note_name(x) for x in pitches[:12])}; most played {common}.")
    else:
        lines.append(f"Main voice: no notes in {cases.SECONDS} seconds.")
    lead = p.lead()
    if lead:
        lines.append(f"Mod voice, at each beat of P0: {' '.join(note_name(x) for x in lead[:12])}.")
    if p.routes:
        lines.append("Routes: " + ", ".join(f"{s} to {d} {w:+d}" for (s, d), w in p.routes.items()) + ".")
    changes = moved(p, b)
    if changes:
        lines.append("Settings changed: " + ", ".join(f"{k} {a} to {v}" for k, (a, v) in sorted(changes.items())) + ".")
    if report.get("faults"):
        lines.append("Faults: " + "; ".join(f"block {blk}: {why}" for blk, why in report["faults"]) + ".")
    return "\n".join(lines)


def sketch(report, before_report):
    """A rough sketch of what is heard, alike for two answers that do the same thing (see the top)."""
    p, b = cases.Playing(report), cases.Playing(before_report)
    pitches = p.pitches()
    return (tuple((on, rate) for on, rate in p.pulsers),
            frozenset((s, d, w > 0) for (s, d), w in p.routes.items()),
            round(2 * math.log2(1 + len(pitches))),                          # how many notes, to within about half again
            frozenset(cases.pitch_class(x) for x in pitches),
            frozenset(round(x / cases.SEMITONE) // 12 for x in pitches),     # which octaves
            frozenset((k, (a or 0) < v) for k, (a, v) in moved(p, b).items()))


def alike(first, second, before_report):
    """Whether two answers (write_changes's results) play alike, and if not, what differs, in a few words."""
    one, two = sketch(first["played"], before_report), sketch(second["played"], before_report)
    parts = ["pulsers", "routes", "number of notes", "pitch classes", "octaves", "settings"]
    differ = [name for name, a, b in zip(parts, one, two) if a != b]
    return not differ, ", ".join(differ)


SYSTEM = """\
You check changes made to a FEZ patch for someone playing it by voice. FEZ is a small synthesiser programmed in a \
Forth-like language; its whole manual is below. Someone else wrote the changes; your job is to find what is wrong with \
them, if anything is."""

ASK = """\
The player said: "{line}"

The patch before:
<patch>
{patch}
</patch>

The changes made for them:
```
{changes}
```

What FEZ then played, in {seconds} seconds:
{account}

Does this do what the player asked, as a musician would mean it? Look for anything wrong: the wrong notes, octave, scale, \
speed, direction or amount, a part that stopped or changed that should not have, something asked for that is missing. \
Answer with YES or NO on the first line, then one sentence saying why."""


def verdict(client, line, patch, result, before_report, manual):
    """(kept, the reason, cost, seconds): the teacher, thinking hard, judges an answer by what FEZ played."""
    ask = ASK.format(line=line, patch=patch.strip(), changes=(result["changes"] or "").strip(), seconds=cases.SECONDS,
                     account=account(result["played"], before_report))
    text, cost, seconds = teacher.ask(client, SYSTEM + "\n\n<manual>\n" + manual + "\n</manual>", ask, "high")
    first, _, rest = text.strip().partition("\n")
    return first.strip().upper().startswith("YES"), rest.strip() or first.strip(), cost, seconds
