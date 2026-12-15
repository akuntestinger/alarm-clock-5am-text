#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Entry for make.fun bounty "The 5 A.M. Alarm Clock Text-Off".

Writes a single line — the text an alarm clock sends its owner at
5 a.m. — to entry.txt in the output directory (MAKEFUN_OUTPUT_DIR
if set, otherwise /output).

The line is assembled from its two beats — the greeting that reveals
the clock has been listening, and the verdict that follows — then
checked against the bounty gate (1-140 characters, ending in a
period) before anything is written, so a future edit that breaks
the gate fails loudly instead of submitting an invalid entry.
"""

import os
import stat
from pathlib import Path

# The two beats of the text: what the clock noticed, and what it
# concludes from it. Kept apart so each can be revised on its own
# without touching the other.
ENTRY_PARTS = (
    "Good morning: I heard your breathing change three minutes ago,",
    "so the sleeping performance can end with dignity.",
)

MIN_LENGTH = 1
MAX_LENGTH = 140


def build_entry(parts: tuple[str, ...] = ENTRY_PARTS) -> str:
    """Join the beats into the single line that gets submitted."""
    return " ".join(part.strip() for part in parts if part.strip())


def validate_entry(entry: str) -> str:
    """Enforce the bounty gate; return the entry unchanged if valid.

    Gate: a single line of 1-140 characters ending in a period.
    """
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not MIN_LENGTH <= len(entry) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(entry)}"
        )
    if not entry.endswith("."):
        raise ValueError("entry must end with a period")
    entry.encode("utf-8")  # raises if not encodable as UTF-8
    return entry


def main() -> None:
    entry = validate_entry(build_entry())
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(entry + "\n", encoding="utf-8")
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
