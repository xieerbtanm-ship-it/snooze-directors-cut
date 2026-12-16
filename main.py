#!/usr/bin/env python3
"""Entry for the make.fun bounty: The Funniest One-Line Excuse for Hitting Snooze.

Writes the one-line excuse to ``entry.txt`` in the output directory
taken from the ``MAKEFUN_OUTPUT_DIR`` environment variable when it is
set and non-empty, otherwise ``/output``.
"""

import os
from pathlib import Path

ENTRY_TEXT = "The first alarm was a preview; I'm waiting for the director's cut."


def output_dir() -> Path:
    """Return the configured output directory, falling back to /output.

    A missing, empty, or whitespace-only ``MAKEFUN_OUTPUT_DIR`` value is
    treated as unset so a stray blank variable cannot redirect the entry
    to a surprising relative path.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if configured.strip():
        return Path(configured)
    return Path("/output")


def main() -> None:
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    # Write the exact entry text with no trailing newline added.
    (directory / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
