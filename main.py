# SPDX-License-Identifier: MIT
"""Write the one-line oversleeping excuse entry deterministically.

Entry text lives in entry.txt; validation first, then an unchanged
write, keeping every run byte-identical.
"""

import os
from pathlib import Path

ENTRY = "I didn't oversleep; my pillow filed a hostage negotiation and my alarm accepted its terms."
MAX_CHARS = 120


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry exceeds {MAX_CHARS} characters: {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8", newline="")


# Guarded entry point: no side effects on import.
if __name__ == "__main__":
    main()
