"""Which answers are kept: the teacher, shown what FEZ played, must find nothing wrong with them.

FEZ itself has already said whether an answer can be taken (it compiles, it is a patch, no block faults when it runs: in
patchwriter.write_changes). What it cannot say is whether the music is what was asked for, and that is where the open models' mistakes were (fez-xr's
blocks/README.md: a climb a semitone high, a kick whose pitch rises). So the teacher is asked again, thinking hard, with what
FEZ played put in words (account), to look for a reason the answer is wrong (verdict).

Two answers to the same line are not asked to agree: for an open request two good answers differ ("gather them into a
little tune": one used the step sequencer, the other a block choosing notes in just intonation; 15 Dec 2026).

What FEZ played comes from fez-play, read with fez-xr's cases.Playing, the same reading its checks use.
"""

import cases                  # fez-xr's blocks/cases.py
import teacher

SETTLED = 3        # a register that changed at no more than this many moments is a setting; more, and it is moving
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]


def note_name(pitch):
    """FEZ's 8.8 pitch (256 to a semitone, C4 = 15360) as a note name: 15360 is C4."""
    semitone = round(pitch / cases.SEMITONE)
    return f"{NAMES[semitone % 12]}{semitone // 12 - 1}"


def settings_in(patch):
    """{register: value} from a patch file's reg lines."""
    out = {}
    for line in patch.splitlines():
        parts = line.split()
        if len(parts) == 3 and parts[0] == "reg" and parts[2].lstrip("-").isdigit():
            out[parts[1]] = int(parts[2])
    return out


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
    # What the code itself set while it played: a block run once with RUN (a drone that opens the gate) makes no step, as
    # fez-play notes a moment only when a pulser fires or a note starts, but the patch as it ends has it. Registers that end
    # other than they began are listed with their values, unless they kept moving (counters, a pitch from note to note),
    # which are named only.
    moves = {}
    for step in report["steps"]:
        for k in step["regs"]:
            moves[k] = moves.get(k, 0) + 1
    ended = {k: (p.start.get(k), v) for k, v in settings_in(report["patch"]).items() if p.start.get(k) != v}
    settled = {k: av for k, av in ended.items() if moves.get(k, 0) <= SETTLED}
    moving = sorted(k for k, n in moves.items() if n > SETTLED)
    if settled:
        lines.append("Set by the code as it played, as they ended: "
                     + ", ".join(f"{k} {a} to {v}" for k, (a, v) in sorted(settled.items())) + ".")
    if moving:
        lines.append("Moving as it played: " + ", ".join(moving) + ".")
    if report.get("faults"):
        lines.append("Faults: " + "; ".join(f"block {blk}: {why}" for blk, why in report["faults"]) + ".")
    return "\n".join(lines)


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


def verdict(client, line, patch, result, before_report, manual, effort="high"):
    """(kept, the reason, cost, seconds): the teacher, thinking hard (unless told otherwise), judges an answer by what FEZ
    played. `result` needs only the changes and what FEZ played with them (write_changes's "changes" and "played")."""
    ask = ASK.format(line=line, patch=patch.strip(), changes=(result["changes"] or "").strip(), seconds=cases.SECONDS,
                     account=account(result["played"], before_report))
    text, cost, seconds = teacher.ask(client, SYSTEM + "\n\n<manual>\n" + manual + "\n</manual>", ask, effort)
    first, _, rest = text.strip().partition("\n")
    return first.strip().upper().startswith("YES"), rest.strip() or first.strip(), cost, seconds
