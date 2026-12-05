"""One-line entry for the make.fun bounty "One Line Only: Your Cat's Honest Review of You" — up to 120 characters."""

import os

MAX_CHARS = 120
ENTRY_LINE = 'Two stars: he bought a $200 cat bed, then seemed shocked I sleep in the box and pay rent in hair.'


def emit_entry():
    """Write the entry line to /output/entry.txt with no trailing newline."""
    assert 1 <= len(ENTRY_LINE) <= MAX_CHARS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    emit_entry()
