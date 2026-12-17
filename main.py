# SPDX-License-Identifier: MIT
"""Write one wholesome, funny prediction about ordinary life in 2030."""

from pathlib import Path

LINE = (
    "In 2030, our smart fridge will text 'no eggs,' and Dad will still "
    "open it three times, hoping the situation has improved."
)
OUTPUT = Path("/output/entry.txt")


def normalize(line: str) -> str:
    """Collapse accidental repeated spaces without changing the joke's wording."""
    normalized = " ".join(line.split())
    if normalized != line:
        # A silent rewrite could hide a typo in the source line, so fail loudly.
        raise ValueError("entry contains irregular whitespace; fix the source")
    return normalized


def validate(line: str) -> None:
    """Check the entry against the bounty's gate before writing it."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    line.encode("utf-8")


def check_prediction_shape(line: str) -> None:
    """Ensure the line really is a 2030 prediction, not just any short text."""
    if "2030" not in line:
        raise ValueError("entry must mention 2030")
    if not line.endswith((".", "!", "?")):
        raise ValueError("entry must end with sentence punctuation")
    if line.count("'") % 2:
        raise ValueError("entry has an unmatched quote")


def main() -> None:
    entry = normalize(LINE)
    validate(entry)
    check_prediction_shape(entry)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
