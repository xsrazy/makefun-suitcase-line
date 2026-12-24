"""Emit the suitcase's single line to the contest output file."""

import os
from pathlib import Path

# The luggage gets exactly one sentence to defend itself.
LINE = "You sat on me to close me, then acted surprised I came home shaped like your decisions."
OUTPUT_PATH = Path("/output/entry.txt")


def check_line(text: str) -> None:
    """Keep the entry to one printable line within the allowed length."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 160:
        raise ValueError("entry length must be between 1 and 160 characters")


def write_entry(text: str, path: Path = OUTPUT_PATH) -> None:
    """Persist the validated line exactly as authored, byte for byte."""
    check_line(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    # Write bytes directly so no trailing newline sneaks in.
    path.write_bytes(text.encode("utf-8"))
    os.chmod(path, 0o644)


def main() -> None:
    write_entry(LINE)


if __name__ == "__main__":
    main()
