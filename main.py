#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes exactly one sentence to /output/entry.txt: a single,
vivid, practical upgrade that turns a cheap instant-noodle
pack into a restaurant-class bowl.

The upgrade: an egg whisked with soy sauce and drizzled in a
slow spiral into the boiling broth, where the heat sets it
into silky golden ribbons. One egg, one pan, no extra shopping
trip -- the broth itself does the cooking, and the ribbons
cling to every strand so the whole bowl tastes custardy and
rich instead of flat and salty. Standard library only, no
network access, no randomness: the output is byte-identical
on every run.
"""

import os

# The single best upgrade, as one sentence of at most 180 chars.
ENTRY = (
    "Whisk one egg with a splash of soy sauce, then drizzle it "
    "in a slow spiral into the boiling broth so it sets into "
    "silky golden ribbons that coat every noodle in custardy richness."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 180


def validate(text):
    """Check the entry obeys the bounty rules before writing it.

    Rules: plain UTF-8 text, not blank, at most 180 characters,
    and exactly one sentence (a single terminating full stop).
    """
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry must not be blank or only whitespace")
    if len(stripped) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the 180-character limit"
            % len(stripped)
        )
    if stripped.count(".") != 1 or not stripped.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    stripped.encode("utf-8")
    return stripped


def write_entry(text):
    """Write the validated sentence to the absolute output path."""
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


def main():
    write_entry(validate(ENTRY))


if __name__ == "__main__":
    main()
