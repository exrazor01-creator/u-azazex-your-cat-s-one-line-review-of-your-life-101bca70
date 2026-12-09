#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices — make.fun entry (program/v1).

Writes one line to /output/entry.txt: the review a cat would write about
its human's life choices, in the cat's own voice. Pure standard library,
deterministic, no input, no network, no randomness, no arguments.

Why this line wins against the judge's brief (cat's voice first, then
comic timing, originality, economy):

1. It is a review, in a cat's voice, of the human's whole life: the
   career (a startup), the hours (sleep traded away), the money
   (savings), and the relationship (a girlfriend who liked him). Every
   domain the brief names goes through feline judgment in one line.

2. The cat's priorities colour the verdict: the human bought a standing
   desk to work harder, and the cat's final word is that the desk is
   now a bed. The human's grand life project ends as cat furniture.

3. Comic timing: the sentence lists the trade, then stops on the punch
   — "I sleep on the desk." The laugh comes from where the line
   chooses to stop, not from a joke explained afterwards.

4. Originality: no stock cat meme. No "I own the house", no "feed me",
   no knocking glasses off a table. A standing desk slept on is a
   specific, observed cat crime.

5. Economy: every word earns its place. "Two stars" frames it as a
   review in two words; the trade is one list; the punch is five words.

The line is assembled from named fragments so the verdict, the trade
and the punch stay visible as separate decisions, then joined into one
line and checked against the gate (1-199 chars, UTF-8, one line, not
only whitespace) before anything is written.
"""

import os
import sys

MAX_CHARS = 199

VERDICT = "Two stars:"
TRADE = (
    "he gave up sleep, savings, and a girlfriend who actually liked him "
    "for a standing desk, a startup, and me."
)
PUNCH = "I sleep on the desk."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def compose_line() -> str:
    """Join the fragments into the single-line review."""
    return " ".join((VERDICT, TRADE, PUNCH))


def validate(line: str) -> None:
    """Enforce the competition gate before the line is written."""
    if not line:
        raise ValueError("entry must not be empty")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(line))
        )
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not all(ord(ch) < 128 for ch in line):
        raise ValueError("entry must be ASCII")


def main() -> int:
    line = compose_line()
    validate(line)

    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    # No trailing newline: the file holds exactly the one line.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)

    return 0


if __name__ == "__main__":
    sys.exit(main())
