#!/usr/bin/env python3
"""Entry for make.fun: One Packet, One Genius Upgrade.

Writes one sentence (1 to 180 characters) to entry.txt in $OUTPUT_DIR
(default /output) and prints it. Pure standard library, deterministic.
"""

import os

ENTRY = (
    "Whisk an egg yolk, a spoon of Kewpie mayo and hot noodle water into "
    "a glossy emulsion, then toss the noodles through it until every "
    "strand is creamy, rich and ramen-shop slick."
)
MAX_CHARS = 180  # sealed gate: UTF-8 text of 1 to 180 characters


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be one line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
