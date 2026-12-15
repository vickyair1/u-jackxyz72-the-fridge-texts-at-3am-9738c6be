#!/usr/bin/env python3
"""The Fridge Texts at 3AM — one-line entry.

The fridge files a dry correction to its owner's favourite piece of
3am self-deception: the supposedly modest single spoonful, taken
with the largest spoon in the drawer. Bureaucratic wording
("unit of measurement") against the serving-spoon reveal is the
whole joke, so the line is assembled from exactly those two parts
and nothing else.
"""

import os

SETUP = "3am. 'One spoonful' of ice cream is not a unit of measurement"
PUNCHLINE = "and that was the serving spoon"


def build_line() -> str:
    line = f"{SETUP}, {PUNCHLINE}."
    assert line.isascii(), "entry must be plain ASCII"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 160, "entry must fit the 1-160 character gate"
    assert line.strip(), "entry must not be only whitespace"
    return line


def main() -> None:
    line = build_line()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
