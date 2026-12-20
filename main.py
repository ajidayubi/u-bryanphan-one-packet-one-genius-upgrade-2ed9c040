#!/usr/bin/env python3
"""Pick the single best instant-noodle upgrade sentence and write it out.

Several candidate sentences are scored for flavour, practicality and
vivid sensory detail. The highest-scoring sentence is written as one
line to entry.txt inside MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

CANDIDATES = [
    "Add a soft egg and some spring onions to make the noodles nicer.",
    "Stir in peanut butter and chili sauce for a richer, creamier bowl.",
    "Top the noodles with cheese and a fried egg for extra comfort.",
    "Squeeze in lime and scatter herbs for a brighter, fresher bowl.",
    "Whisk an egg yolk into the hot broth for a silky, golden sauce.",
    (
        "Bloom the seasoning packet in hot garlic oil until brick-red "
        "and fragrant, then toss in the noodles so every springy strand "
        "glistens with toasty, slurp-worthy spice."
    ),
]

FLAVOUR_WORDS = (
    "garlic", "spice", "toasty", "fragrant", "chili", "rich", "richer",
    "creamy", "creamier", "seasoning", "oil",
)
PRACTICAL_WORDS = (
    "add", "stir", "top", "bloom", "toss", "packet", "hot",
)
VIVID_WORDS = (
    "brick-red", "fragrant", "springy", "glistens", "toasty",
    "slurp-worthy", "soft", "fried", "silky", "golden", "brighter",
)
VAGUE_WORDS = ("nicer", "extra", "comfort", "fresher")


def _hits(text, words):
    return sum(word in text for word in words)


def score(sentence):
    """Score one candidate: flavour first, then practical, then vivid."""
    text = sentence.lower()
    flavour = _hits(text, FLAVOUR_WORDS)
    practical = _hits(text, PRACTICAL_WORDS)
    vivid = _hits(text, VIVID_WORDS)
    total = flavour * 3 + practical * 2 + vivid * 2
    # Using the packet already in hand beats buying extra ingredients.
    if "seasoning packet" in text:
        total += 4
    # Vague praise tells the eater nothing concrete.
    total -= _hits(text, VAGUE_WORDS) * 2
    if len(sentence) > 180:
        total -= 20
    if sentence.count(".") != 1:
        total -= 10
    return total


def main():
    winner = max(CANDIDATES, key=score)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(winner + "\n")


if __name__ == "__main__":
    main()
