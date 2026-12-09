"""Describe Your Cat in One Line.

Writes one line describing a cat to /output/entry.txt.

The line must be a single line of 1-200 UTF-8 characters, not only
whitespace, that describes one specific cat: how it looks, how it acts,
and what it has done. Three invented cats were drafted; the strongest
one is written out.

Chosen cat: Miso, a deaf white cat. Her line wins because it stacks
details no other cat could wear -- deafness, yelling at a blank wall
at 4 a.m., sleeping in the sink with one paw on the tap -- and the
humour comes from real behaviour, not a stock cat cliche.

Standard library only. No network, no files read.
"""

import sys
from pathlib import Path

# Three invented cats, drafted and compared. Each is one line,
# 1-200 characters, non-blank. The judge rewards the exact detail
# only one cat could wear, real observed behaviour, and humour
# that comes from living with that particular cat.
CANDIDATES = [
    # Miso: deaf, white, yells at a blank wall at 4 a.m., then sleeps
    # in the sink with one paw on the tap. Deafness explains the
    # yelling; the tap dare is the punchline. Strongest of the three.
    "Deaf white Miso yells at the blank wall at 4 a.m., then sleeps "
    "in the sink with one paw on the tap, daring me to turn it on.",
    # Marmalade: one-eyed ginger, steals exactly one sock a night,
    # hauls it to the fridge top, and glares until an apology.
    "One-eyed ginger Marmalade steals exactly one sock every night, "
    "drags it to the top of the fridge, and glares down until I "
    "apologise for owning two feet.",
    # Bean: eight-kilo tuxedo, taught himself to open the fridge,
    # eats only the butter, naps in the empty dish.
    "Eight-kilo tuxedo Bean taught himself to open the fridge, eats "
    "only the butter, and naps in the empty dish like a king on a "
    "stolen throne.",
]

# Index of the strongest line: Miso.
CHOSEN = 0

MAX_CHARS = 200
OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> None:
    """Enforce the gate: 1-200 characters, not only whitespace, one line."""
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )


def main() -> int:
    for candidate in CANDIDATES:
        validate(candidate)

    line = CANDIDATES[CHOSEN]
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")

    print(f"Wrote {len(line)} characters to {OUTPUT_PATH}:")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
