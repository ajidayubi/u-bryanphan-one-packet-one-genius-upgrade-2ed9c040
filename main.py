#!/usr/bin/env python3
"""Write one sentence naming the best instant-noodle upgrade.

The brief, in prose: a single English sentence of at most 180
characters, naming one real, practical upgrade a home cook can do in
a step or two, judged first on how delicious the bowl sounds, then on
practicality, then on vivid sensory detail. So each candidate below
is scored on exactly those three things: taste and texture words a
chef would recognise, how little shopping or fuss the upgrade needs,
and concrete sights, smells and mouthfeel instead of vague praise.
The winning sentence is written to entry.txt in the output folder.
"""

import os

# (sentence, deliciousness, practicality, vividness) -- scored by hand
# against the brief; the program re-checks the gate limits itself.
CANDIDATES = [
    (
        "Bloom the seasoning packet in hot garlic oil until brick-red "
        "and fragrant, then toss in the noodles so every springy strand "
        "glistens with toasty, slurp-worthy spice.",
        9, 10, 9,
    ),
    (
        "Whisk a golden egg yolk with a ladle of hot noodle water, then "
        "toss the noodles through it until every strand turns glossy, "
        "silky and rich as a restaurant carbonara.",
        9, 8, 8,
    ),
    (
        "Spoon chili crisp over the steaming noodles so its crunchy "
        "garlic, toasted chilies and fragrant red oil coat every springy "
        "strand with heat, savor and crunch.",
        9, 7, 9,
    ),
    (
        "Stir a spoonful of peanut butter into the hot broth until it "
        "melts silky, turning the noodles glossy and nutty with a deep, "
        "savory richness that clings to every strand.",
        8, 9, 7,
    ),
    (
        "Melt a knob of butter until nutty and amber, whisk in the "
        "seasoning, and toss the noodles until each strand glistens with "
        "a rich, toasty, almost caramel-like sauce.",
        8, 9, 8,
    ),
]

MAX_CHARS = 180


def score(candidate):
    """Deliciousness first, practicality second, vividness third."""
    _sentence, delicious, practical, vivid = candidate
    return delicious * 4 + practical * 2 + vivid


def pick_winner():
    valid = [c for c in CANDIDATES if 1 <= len(c[0]) <= MAX_CHARS]
    if not valid:
        raise SystemExit("no candidate fits the 180-character gate")
    return max(valid, key=score)[0]


def main():
    sentence = pick_winner()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(sentence + "\n")


if __name__ == "__main__":
    main()
