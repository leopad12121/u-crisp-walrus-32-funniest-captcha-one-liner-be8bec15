#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — the entry program.

One line, at most 200 characters, that a CAPTCHA challenge says to the
human trying to prove they are not a robot. The joke comes from the
machine's own voice: its suspicion, its tiny bit of power, its fake
politeness. The challenge measured the human's cursor, found it too
perfect, and now — with perfect manners — orders the human to wobble
more convincingly. Picked from 10 drafted candidates against the judge
brief (the line that lands hardest wins) and revised once.

Deterministic: the same line on every run. Python 3.13 stdlib only,
no network, no input files.
"""

import os
from pathlib import Path

TEXT = (
    "Your cursor moved in a perfectly straight line for 0.4 seconds. "
    "Humans wobble. Please wobble more convincingly and try again."
)


def write_entry() -> Path:
    """Write the entry to $MAKEFUN_OUTPUT_DIR/entry.txt, gated 1-200 chars."""
    text = TEXT.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} chars, must be 1-200")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    return target


if __name__ == "__main__":
    print(write_entry())
