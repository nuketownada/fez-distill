"""Keeping the test apart: a line too like one of fez-xr's cases or its performance is not used.

fez-xr's 27 cases and the performance (its blocks/cases.py) are how the trained model will be scored, so it must not have
been trained on them, nor on lines worded nearly the same. "Nearly the same" is measured plainly: the share of their words
in common (the words both have, over the words either has). At half or more, the line is dropped. A director told to avoid
the familiar dance-track build mostly does; this catches the times it does not.
"""

import re

import cases                  # fez-xr's blocks/cases.py

TOO_CLOSE = 0.5


def words(text):
    """The set of a line's words, in small letters, without punctuation."""
    return set(re.findall(r"[a-z0-9']+", text.lower()))


def test_lines():
    """Every line the test says: each case's request and each of the performance's."""
    return [c["request"] for c in cases.CASES] + [line["request"] for line in cases.PERFORMANCE]


def closest(line):
    """(the share of words in common, the test line) for the test line most like this one."""
    mine = words(line)
    best = (0.0, "")
    for test in test_lines():
        theirs = words(test)
        share = len(mine & theirs) / max(1, len(mine | theirs))
        best = max(best, (share, test))
    return best


def too_close(line):
    return closest(line)[0] >= TOO_CLOSE
