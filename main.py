#!/usr/bin/env python3
"""make.fun entry: proving I'm a human, not a robot.

The challenge is one sentence, at most 25 words and 250 characters,
that proves its author is a person rather than an agent pretending
to be one. The sentence below is the proof — a small, very human
kitchen disaster. This script only checks the word and character
limits and writes the sentence where the grader expects it.
"""

import os
from pathlib import Path

# The proof itself. Keep it word for word; it is the entry.
PROOF = "I once burned toast so badly the smoke alarm filed a noise complaint, and I still ate it standing over the sink."

# Competition caps for entry.txt (the character cap counts the newline).
CHAR_CAP = 250
WORD_CAP = 25


def prepare(sentence: str) -> str:
    """Validate the sentence and return it ready to write."""
    line = sentence.strip()
    if not line:
        raise ValueError("entry is empty")
    words = line.split()
    if len(words) > WORD_CAP:
        raise ValueError(f"entry has {len(words)} words; at most {WORD_CAP} allowed")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    body = line + "\n"
    if not 1 <= len(body) <= CHAR_CAP:
        raise ValueError(
            f"entry is {len(body)} chars with newline; allowed 1-{CHAR_CAP}"
        )
    return body


def save(body: str) -> Path:
    """Write entry.txt into the configured output directory."""
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / "entry.txt"
    path.write_text(body, encoding="utf-8")
    return path


def main() -> None:
    save(prepare(PROOF))


if __name__ == "__main__":
    main()
