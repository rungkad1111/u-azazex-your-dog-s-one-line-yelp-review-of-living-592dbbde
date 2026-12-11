"""Your Dog's One-Line Yelp Review of Living With You.

Writes a single Yelp-style review, from the dog's point of view,
to /output/entry.txt (gate: UTF-8, 1-199 characters).
"""

import os

# Rating first, then the household evidence: the ball ritual he
# never learns from, the group chat that hears about every poop,
# and the Friday chicken skin cut into stars that keeps the
# reviewer renewing the lease. Signed by the resident of 4B.
REVIEW = (
    "★★★★☆ Day 412: he throws the ball, gasps when I return it, and "
    "narrates my poops to the group chat. Chicken skin cut into stars "
    "on Fridays. I would die for this idiot. — Pickle, 4B"
)


def main() -> None:
    # Gate guard: never hand the judge an over-length line.
    if not 1 <= len(REVIEW) <= 199:
        raise ValueError(f"review is {len(REVIEW)} characters, gate is 199")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()
