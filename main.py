"""Call the Bitcoin number.

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026 to
/output/entry.txt: a definite price number plus one sentence of reasoning.
Deterministic, no network, no randomness: the entry text is a constant.
"""

import os

ENTRY = (
    "Bitcoin will be $44,850 at 00:00 UTC on 8 December 2026 because "
    "dip buyers who absorbed the flush to $40,833 on 5 December keep "
    "defending the $42,000 breakout, squeezing shorts toward $45,000 "
    "resistance."
)


def main():
    os.umask(0o022)
    # Gate check, mirroring the competition gate: 1-280 UTF-8 chars,
    # not only whitespace.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
