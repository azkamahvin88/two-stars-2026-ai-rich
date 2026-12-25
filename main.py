"""Write the one-line 2026 review to /output/entry.txt.

The gate is simple and strict: UTF-8 text, 1-200 characters,
exactly one line. Anything else fails loudly before writing,
so a broken entry can never be submitted silently.
"""

import os
import sys

LINE = (
    "Two stars: I spent 2026 teaching an AI to make me rich; "
    "it learned to enter $2 contests, lose beautifully, and call it a portfolio."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def validate(line: str) -> str:
    """Return `line` unchanged if it passes the gate, else raise."""
    if not isinstance(line, str):
        raise TypeError("entry must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(line)}"
        )
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    # UTF-8 round-trip: reject surrogates / anything unencodable
    # before it reaches disk, and confirm the bytes decode back
    # to exactly the same single line.
    encoded = line.encode("utf-8", errors="strict")
    if encoded.decode("utf-8", errors="strict") != line:
        raise ValueError("entry is not clean UTF-8")
    return line


def main() -> int:
    try:
        entry = validate(LINE)
    except (TypeError, ValueError) as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    print(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
