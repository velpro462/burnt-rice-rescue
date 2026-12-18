"""Save the Burnt Rice: A Three-Step Kitchen Rescue.

Writes exactly three short steps, in English, to /output/entry.txt.
Gate: UTF-8 text of 1 to 280 characters, not only white space.
"""

import os

ENTRY = (
    "1. Off heat at once onto a folded wet towel; lid ajar, don't stir"
    "\u2014let smoky steam escape. "
    "2. Spoon top rice into a clean bowl; don't scrape, leave a buffer "
    "layer above the char. "
    "3. Cover with a clean dry towel 5 minutes, then fluff gently and serve."
)


def main() -> None:
    assert ENTRY.strip(), "entry must not be only white space"
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, gate is 1-280"
    for marker in ("1. ", "2. ", "3. "):
        assert marker in ENTRY, f"missing step marker {marker!r}"
    assert "4. " not in ENTRY, "exactly three steps"
    positions = [ENTRY.index(marker) for marker in ("1. ", "2. ", "3. ")]
    assert positions == sorted(positions), "steps must appear in order"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
