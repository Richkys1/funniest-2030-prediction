# SPDX-License-Identifier: MIT
"""Write one wholesome, funny prediction about ordinary life in 2030."""

from pathlib import Path

LINE = (
    "In 2030, our smart fridge will text 'no eggs,' and Dad will still "
    "open it three times, hoping the situation has improved."
)
OUTPUT = Path("/output/entry.txt")


def validate(line: str) -> None:
    """Check the entry against the bounty's gate before writing it."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    line.encode("utf-8")


def main() -> None:
    validate(LINE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
