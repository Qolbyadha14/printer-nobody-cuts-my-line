#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Printer Gave for Jamming Again.

Deterministic entry program for the make.fun bounty: writes exactly
one line of English (160 characters or fewer), in the printer's own
first-person voice, to ``entry.txt`` in the output directory.

The angle, chosen after scanning the field's title saturation
(cyan cartridges, boarding passes, paper trays, toner and hostage
negotiations dominate), is the one vehicle almost nobody used: the
print queue. This printer is not tired and it is not broken. It is
enforcing queue etiquette, punishing a two-page rental application
for cutting ahead of a 214-page tax PDF that has waited since March.
The punchline lands in the final short sentence.

No network, no randomness, no clock, no model call: the same line
is written on every run.
"""

import os
from pathlib import Path

ENTRY = (
    "I jammed on page 1 of your 2-page rental application because it "
    "cut ahead of the 214-page tax PDF that's waited in my queue "
    "since March. Nobody cuts my line."
)

MAX_CHARS = 160


def output_dir() -> Path:
    """Return the directory the grader expects ``entry.txt`` in."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    default = Path("/output")
    return default if default.is_dir() else Path.cwd()


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry must be 1..{MAX_CHARS} characters")
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise ValueError("entry must be exactly one trimmed line")
    if not ENTRY.startswith("I jammed"):
        raise ValueError("entry must be the printer's first-person excuse")
    if ENTRY.startswith(('"', "'")) or ENTRY.endswith(('"', "'")):
        raise ValueError("entry must not be wrapped in quotation marks")
    target = output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
