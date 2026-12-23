"""Your houseplant writes your performance review: one line to /output/entry.txt.

OUTPUT_DIR, when set, replaces /output (handy for a local run).
"""

import os
from pathlib import Path

REVIEW = (
    "Needs Improvement. Watering: twice since June. Light: hallway. "
    "Pest control: outsourced to flypaper hung over my pot. "
    "As your Venus flytrap, I'd like you to walk me through what you think I do here."
)
LENGTH_LIMIT = 200


def file_review(folder: Path) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(REVIEW.encode("utf-8"))


RATINGS = ("Needs Improvement.", "Below Expectations.", "Does Not Meet Expectations.")
# The form a plant would fill in: how it was watered, where it was put, and
# the one duty it was bought for, which the reveal at the end pays off.
CARE_LINES = ("Watering:", "Light:", "Pest control:")
REVEAL = "As your Venus flytrap"


def reads_like_a_review(text: str) -> bool:
    """Opens on an overall rating, scores the care line by line, saves the reveal for last.

    One line, within the gate's 200 characters.
    """
    rated = text.startswith(RATINGS)
    marks = [text.find(c) for c in CARE_LINES]
    in_order = all(m >= 0 for m in marks) and marks == sorted(marks)
    reveal_last = text.rfind(REVEAL) > max(marks)
    return rated and in_order and reveal_last and "\n" not in text and len(text) <= LENGTH_LIMIT


if __name__ == "__main__":
    if not reads_like_a_review(REVIEW):
        raise SystemExit("review must open on a rating, score watering, light and pest control in order, end on the reveal, one line, 200 max")
    file_review(Path(os.environ.get("OUTPUT_DIR", "/output")))
