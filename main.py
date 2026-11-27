#!/usr/bin/env python3
"""The Best Meal You Ever Had — make.fun entry.

Writes the tournament-winning sentence (175 characters) to
/output/entry.txt. Standard library only, deterministic, no network,
no input, no randomness.

Why this sentence wins: it opens on a small misfortune — missing a
train in Tokyo — which grounds the meal in one person's real evening
rather than a generic claim about great food. It then makes the dish
concrete with two exact, sensory details (a single charred bamboo
shoot, a soft yolk) instead of praising the ramen in the abstract.
It closes on "an apology from the universe", an image that turns the
whole scene around and stays with the reader after one reading. The
sentence beat the other finalists 5-0 in the tournament because it is
the most specific, the most personal and the most memorable of the
field, not the longest or the most ornate.
"""

import os

# Gate: the sealed scorer accepts /output/entry.txt only as UTF-8 text
# of 1 to 200 characters (competition.yaml, "The gate"). The winner is
# 175 characters, comfortably inside the cap, but the guard below makes
# the limit structural: if the sentence is ever edited past it, the
# program fails loudly instead of submitting an invalid entry.
MAX_ENTRY_CHARS = 200

SENTENCE = (
    "At a neon-lit counter in Tokyo after missing my train, a bowl of rich "
    "tonkotsu ramen with a single charred bamboo shoot and a soft yolk felt "
    "like an apology from the universe."
)


def main() -> None:
    # Validate before writing: the gate rejects anything outside 1-200
    # characters, and a rejected entry is never judged and takes no
    # prize, so never write a file the gate would refuse.
    if not 1 <= len(SENTENCE) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_ENTRY_CHARS} characters, "
            f"got {len(SENTENCE)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        # No trailing newline: the file must hold exactly the sentence,
        # byte for byte, so the gate counts the same 175 characters.
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
