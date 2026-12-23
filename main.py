"""Blooming For Your Ex — the houseplant files its annual review.

The evidence is entered first (a month of drought, one flood, and the
tutorials watched beside the pot), then the flat appraisal verdict, and
finally the correction: the bloom is not drama, it is for someone else.
"""

import os
from pathlib import Path

LINE = (
    "Annual review: 31 days dry, one flood, 11 tutorials watched "
    "beside me. Effort noted. Competence not observed. I am not "
    "dramatic; I am blooming for your ex."
)

# The beats the review must keep: measured neglect, the verdict, the twist.
BEATS = ("31 days dry", "one flood", "Competence not observed",
         "blooming for your ex")


def check(line: str) -> str:
    """Hold the entry to the gate: one line, 1..200 chars, beats intact."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, cap is 200")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("line must be a single non-empty line")
    if line != line.strip():
        raise ValueError("line must carry no padding at either end")
    for beat in BEATS:
        if beat not in line:
            raise ValueError(f"appraisal beat missing: {beat}")
    return line


def main() -> None:
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(check(LINE), encoding="utf-8")


if __name__ == "__main__":
    main()
