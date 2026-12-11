"""Your Dog's One-Line Yelp Review of Living With You.

Writes the dog's one-line Yelp review of living with its owner to
/output/entry.txt. Deterministic, standard library only, no network,
no environment secrets. The output never changes between runs.
"""

import os
from pathlib import Path

REVIEW = (
    "Three stars. The human leaves for 'five minutes' and returns "
    "four hours later smelling of other dogs. "
    "The couch, however, remains five stars."
)

OUT_DIR = Path(os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    count = len(REVIEW)
    if count < 1 or count > 199:
        raise ValueError(f"review is {count} characters; the gate allows 1-199")
    if not REVIEW.strip():
        raise ValueError("review must contain more than whitespace")
    if "\n" in REVIEW or "\r" in REVIEW:
        raise ValueError("review must be a single line (no newline characters)")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "entry.txt").write_text(REVIEW, encoding="utf-8")
    print(f"wrote a {count}-character review")


if __name__ == "__main__":
    main()
