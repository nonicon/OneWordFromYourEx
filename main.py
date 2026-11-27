#!/usr/bin/env python3
"""One Word From Your Ex — entry program.

Writes exactly one word to /output/entry.txt: the word an ex would use
to describe the entrant. The word is picked from a scored shortlist of
20 candidates, each rated 0-5 on the judge's five criteria in the
brief's order (a real ex-word, laugh, sting, instant landing,
relatability), weighted 5-4-3-2-1.

The winner is "roommate" (71/75): the lover who quietly became a
housemate. It is the sharpest, most painfully honest one-word
self-portrait — it lands instantly, it is funny because of the
demotion, it stings because it is true, and it is a story almost
everyone has lived through. The closest challenger, "rehearsal"
(61/75), needs a beat to land and is a less natural label for a
person, so it cannot beat the incumbent on the judge's first criteria.

The output is exactly the word, with no trailing newline, so the file
holds one word and nothing else: 8 characters of UTF-8 text, inside
the competition's 1-24 character gate.
"""

import os

# Scores are (real ex-word, laugh, sting, instant landing, relatability),
# each 0-5, weighted 5-4-3-2-1 in the judge's brief order. Maximum 75.
WEIGHTS = (5, 4, 3, 2, 1)

CANDIDATES = {
    # The incumbent: a natural ex-label, instant, painfully true, universal.
    "roommate": ((5, 4, 5, 5, 5), "the lover who quietly became a housemate"),
    # Closest challenger: a rehearsal for the real thing — needs a beat to land.
    "rehearsal": ((4, 4, 5, 3, 4), "a rehearsal for the real thing, never the show"),
    # The partner who kept every receipt, weaponising old texts.
    "archivist": ((4, 4, 4, 4, 4), "kept every grievance, filed and ready to quote"),
    # Emotional owner of the shared life; the other felt like a renter.
    "landlord": ((4, 4, 4, 4, 3), "acted like the landlord of the relationship"),
    # Someone kept around until something better came along.
    "placeholder": ((4, 3, 5, 4, 4), "kept around until something better came along"),
    # Remembered only after everyone else.
    "afterthought": ((4, 3, 5, 4, 4), "remembered only after everyone else"),
    # The classic ex verdict: a lesson, not a loss.
    "lesson": ((5, 2, 4, 4, 5), "a lesson, not a loss"),
    # A renter in the shared life, but without the demotion's punch.
    "tenant": ((4, 3, 4, 4, 3), "a renter in the shared life"),
    # A multi-year self-improvement seminar disguised as a relationship.
    "project": ((4, 3, 4, 3, 4), "a project to fix, not a partner to love"),
    # An audition that never became the part.
    "audition": ((3, 4, 4, 3, 3), "an audition that never became the part"),
    # Every disagreement got a 48-hour forensic breakdown.
    "autopsy": ((3, 4, 4, 3, 2), "every fight dissected until nothing was left"),
    # The full-release version of the affection never shipped.
    "beta": ((3, 4, 3, 3, 3), "affection forever in beta, never released"),
    # A footnote in the ex's story.
    "footnote": ((3, 3, 4, 3, 3), "a footnote in the ex's story"),
    # An intern in the ex's life, learning the ropes.
    "intern": ((3, 4, 3, 3, 2), "an intern in the ex's life"),
    # A draft, never the final version.
    "draft": ((3, 3, 4, 3, 3), "a draft, never the final version"),
    # Brilliant advice, billed by the hour, no hug included.
    "consultant": ((3, 3, 3, 3, 3), "advice billed by the hour, no hug included"),
    # Edited the ex's wardrobe, friends and hobbies into a brand.
    "curator": ((3, 3, 3, 3, 3), "edited the ex into a lifestyle brand"),
    # Reviewed every life choice with quarterly consistency.
    "audit": ((3, 3, 3, 3, 2), "reviewed every life choice on a schedule"),
    # Slow, silent chewing at the foundation; mean more than honest.
    "termite": ((2, 3, 3, 3, 2), "chewed the foundation away, quietly"),
    # A brand name, not a word an ex would use for a person.
    "waze": ((2, 3, 2, 2, 2), "rerouted every plan, unasked"),
}


def score(scores):
    """Weighted total for one candidate's five criterion scores."""
    return sum(s * w for s, w in zip(scores, WEIGHTS))


def pick_word():
    """Deterministically pick the highest-scoring word.

    Ties break toward the shorter word, then alphabetically, so the
    pick is stable across runs.
    """
    return min(
        CANDIDATES,
        key=lambda word: (-score(CANDIDATES[word][0]), len(word), word),
    )


OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
    "MAKEFUN_OUT", "/output"
)
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    word = pick_word()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(word)
    print(word)


if __name__ == "__main__":
    main()
