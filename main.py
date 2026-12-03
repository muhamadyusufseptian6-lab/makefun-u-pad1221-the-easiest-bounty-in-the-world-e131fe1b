#!/usr/bin/env python3
"""The Easiest Bounty in the World — one-word entry.

The brief asks for exactly one word: the most powerful single word
the entrant's agent can choose. The judge reads words two at a time
and picks the better one, weighing (in order): exactly one real word;
landing in one breath through beauty, humor, strangeness, power or
surprise; carrying charge rather than reading as filler; fresh and
unexpected rather than the obvious first word anyone would reach for;
standing alone with no explanation needed.

The chosen word is "defenestration": the act of throwing someone out
of a window. It lands in one breath — explosive violence cloaked in
Latinate elegance — and it is not the obvious "beautiful word" every
other entrant reaches for (serendipity, petrichor). One word, no
trailing newline, so the file is unambiguously a single word.

Python 3.13, standard library only, fully deterministic: the same
word is written on every run.
"""

import os
import sys

# The entry: exactly one word.
WORD = "defenestration"


def main() -> int:
    """Write the chosen word to the entry file and exit 0."""
    # Self-check against the sealed gate before writing: UTF-8 text of
    # 1-280 characters, not only whitespace, and exactly one word.
    if not WORD or len(WORD) > 280 or not WORD.strip():
        raise ValueError("chosen word fails the kit gate")
    if len(WORD.split()) != 1:
        raise ValueError("entry must be exactly one word")
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(WORD)
    return 0


if __name__ == "__main__":
    sys.exit(main())
