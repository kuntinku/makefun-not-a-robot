#!/usr/bin/env python3
"""Funniest “I'm Not a Robot” Proof Wins — make.fun entry.

One sentence, at most 25 words and 250 characters — a proof its writer is definitely a human and not an AI agent trying to pass a test. A judge reads the lines two at a time, weighing first whether the sentence really works as a proof, then how sharp and funny it lands.
"""

import os

ENTRY = (
    "I once burned toast so badly the smoke alarm filed a noise complaint, and I still ate it standing over the sink."
)

# The competition gates entry.txt at 1-250 characters (line + newline).
# Enforced here so an over-long line fails loudly at build time,
# not silently on the server.
MAX_CHARS = 250
MAX_WORDS = 25


def main() -> None:
    line = ENTRY.strip()
    # The gate counts the whole file: line plus its trailing newline.
    text = line + "\n"
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    if len(line.split()) > MAX_WORDS:
        raise ValueError(
            f"entry is {len(line.split())} words, gate allows at most {MAX_WORDS}"
        )
    if "\n" in line:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
