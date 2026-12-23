"""Write one line spoken by a suitcase after the trip to /output/entry.txt."""

import os

LINE = "You sat on me to close me, then acted surprised I came home shaped like your decisions."


def validate(line):
    """Check the gate: UTF-8 text, one line, 1-160 characters, not only whitespace."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    line.encode("utf-8")
    if not (1 <= len(line) <= 160):
        raise ValueError("entry must be 1-160 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    return line


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
