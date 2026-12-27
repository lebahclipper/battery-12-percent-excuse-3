"""Battery at 12 Percent: The Funniest One-Line Excuse.

The battery pleads its case in one breath: it warned its owner,
got ignored in favour of 4K filming, and clocked out mid-word.
The entry is written to /output/entry.txt (OUTPUT_DIR only
overrides the directory for local testing).
"""

import os
from pathlib import Path

# Built from three beats so the punchline lands last:
# the ignored warning, the owner's offence, the abrupt exit.
_BEATS = (
    "You ignored my 20% warning, ",
    "filmed in 4K at 15%, ",
    "so at 12% I clocked out mid-sen—",
)

MAX_CHARS = 140


def excuse() -> str:
    line = "".join(_BEATS).strip()
    assert 1 <= len(line) <= MAX_CHARS, f"entry is {len(line)} chars"
    return line


def write_entry() -> Path:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(excuse(), encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry()
