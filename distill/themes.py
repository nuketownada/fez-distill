"""What the director's scripts are about: an idea for the piece, a kind of player, and the patch it starts from.

The ideas lean on what FEZ is good at and away from the dance track built up part by part (kick, bass, chords, lead, a gate,
a riser), since fez-xr's performance script, which is part of the test, is that. A piece may still have a beat; it is just
not where the scripts begin.

A theme is picked by number, so that the same number always gives the same theme and a run can be made again.
"""

IDEAS = [
    "a slow ambient drone that drifts, with the delay and the reverb doing most of the work",
    "a generative melody that the cellular automaton chooses, in a pentatonic scale",
    "a melody steered by the Lorenz attractor, wandering but in key",
    "a repeating sequence from the Turing machine that slowly mutates",
    "dub chords with a long tape echo, sparse and spacious",
    "a minimal pulse piece: one sound, small changes over time",
    "a granular texture made from the buffer, frozen and scattered",
    "gamelan-like bells in just intonation, interlocking patterns",
    "a slow, bluesy line in just intonation, bending between notes",
    "a fast chiptune arpeggio that changes chord every bar",
    "a West Coast plucked sound: wavefolding and a low pass gate, notes that ring and die",
    "a polyrhythm: two pulsers at different rates, the parts drifting against each other",
    "a dark, slowly opening filter sweep over a held note",
    "a music box tune that gets stranger as it goes",
    "a rhythmic texture with no clear pitch: noise, clicks and filters",
    "a call and response between the two voices",
]

PLAYERS = [
    "a musician who uses note names, scales and some synth words, loosely",
    "someone with no music training, who describes how it should feel or what it should sound like",
    "a sound designer who talks about tone, texture and space",
    "someone terse, who says as little as they can",
    "someone who changes their mind and corrects what they just asked for",
]


def theme(n, starts):
    """Theme n (any number): an idea, a player and a start from `starts` (starts.all_starts()), each going round its list
    at a different pace, so that the combinations differ. A script's length, 6 to 10 lines, goes round too."""
    name, patch = starts[n % len(starts)]
    return {"number": n, "idea": IDEAS[n % len(IDEAS)], "player": PLAYERS[(n // 2) % len(PLAYERS)],
            "start": name, "patch": patch, "lines": 6 + n % 5}
