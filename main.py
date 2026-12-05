"""One-line entry for "One Line Only: Your Cat's Honest Review of You": one line, at most 120 characters."""

import os

MAX_CHARS = 120

ENTRY_LINE = 'Two stars: he bought a $200 cat bed, then seemed shocked I sleep in the box and pay rent in hair.'


def emit_entry() -> None:
    assert 1 <= len(ENTRY_LINE) <= MAX_CHARS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE)


if __name__ == "__main__":
    emit_entry()
