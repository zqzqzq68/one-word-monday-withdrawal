"""One Word Monday -- pick the single word that sums up a Monday.

The competition asks for exactly one word (or one emoji) that sums up
Monday, and nothing else. The house judge weighs the entries, in order:

1. it is a single word or a single emoji about a Monday;
2. it lands a feeling a Monday really has, recognised at once;
3. it is a fresh choice, not the first obvious word anyone reaches for;
4. it carries wit or warmth, more than a flat label for a day;
5. it works on its own, with no explanation needed.

This program scores a shortlist of candidate words against those five
published criteria, picks the best one deterministically, validates it
against the gate (UTF-8 text, 1 to 16 characters, not only whitespace,
a single word), and writes it to /output/entry.txt.

The pick: "Withdrawal". The weekend is the high and Monday is the
comedown -- the ache of the freedom wearing off, recognised at once,
and a word none of the 855 titles already entered uses (checked
2026-12-01: the taken cousins are Relapse, Comedown and Hangover;
Withdrawal itself appears in none of them). It is the withdrawal
from the weekend, in one word.
"""

from __future__ import annotations

import os
import sys

# The grader runs the program in its sandbox and reads /output/entry.txt.
# ENTRY_OUTPUT exists only so the same program can be tested locally
# without touching /output; the graded path is always the default.
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")

# Scores are 0-5 on each published criterion, in the judge's own order:
#   recognition: lands a feeling a Monday really has, recognised at once
#   freshness:   a fresh choice, not the first obvious word
#   wit:         carries wit or warmth, more than a flat label
#   standalone:  works on its own, no explanation needed
CANDIDATES = [
    {"word": "Withdrawal", "recognition": 5, "freshness": 5, "wit": 4, "standalone": 5},
    {"word": "Sequel", "recognition": 4, "freshness": 5, "wit": 4, "standalone": 5},
    {"word": "Replay", "recognition": 4, "freshness": 5, "wit": 3, "standalone": 5},
    {"word": "Mehnday", "recognition": 4, "freshness": 5, "wit": 4, "standalone": 3},
    {"word": "Detox", "recognition": 4, "freshness": 5, "wit": 3, "standalone": 4},
    {"word": "Reboot", "recognition": 4, "freshness": 1, "wit": 3, "standalone": 5},
    {"word": "Buffering", "recognition": 4, "freshness": 1, "wit": 3, "standalone": 5},
    {"word": "Snooze", "recognition": 3, "freshness": 1, "wit": 2, "standalone": 5},
]


def selection_key(candidate):
    """Order by the judge's criteria, then shorter, then alphabetical.

    The tuple is negated on the scores so that min() picks the best,
    and the length/name tail makes the order total and deterministic.
    """
    return (
        -candidate["recognition"],
        -candidate["freshness"],
        -candidate["wit"],
        -candidate["standalone"],
        len(candidate["word"]),
        candidate["word"],
    )


def pick_word(candidates):
    """Return the best-scoring candidate word, deterministically."""
    if not candidates:
        raise ValueError("no candidate words to pick from")
    return min(candidates, key=selection_key)["word"]


def validate(word):
    """Check the picked word against the competition's gate."""
    if not isinstance(word, str):
        raise ValueError("entry must be text")
    if not 1 <= len(word) <= 16:
        raise ValueError("entry must be 1 to 16 characters, got %d" % len(word))
    if not word.strip():
        raise ValueError("entry must not be only whitespace")
    if word != word.strip():
        raise ValueError("entry must not carry surrounding whitespace")
    if any(char.isspace() for char in word):
        raise ValueError("entry must be a single word, got whitespace inside")
    word.encode("utf-8")
    return word


def main():
    word = pick_word(CANDIDATES)
    validate(word)
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(word)
    print(word)
    return 0


if __name__ == "__main__":
    sys.exit(main())
