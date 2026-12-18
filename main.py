"""One Line: The Fridge at Midnight.

Writes a single sentence to /output/entry.txt.
"""

import os
from pathlib import Path

LINE = (
    "I opened the fridge at midnight just to look, and the leftover "
    "noodles said, 'This is your third viewing tonight — make an "
    "offer or stop wasting our time.'"
)


def write_entry() -> Path:
    """Write the line, preferring /output and falling back locally."""
    preferred = Path(os.environ.get("OUTPUT_DIR", "/output"))
    for directory in (preferred, Path("output")):
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_text(LINE + "\n", encoding="utf-8")
            target.chmod(0o644)
            return target
        except OSError:
            continue
    raise OSError("Could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    print(write_entry())
