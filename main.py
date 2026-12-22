"""Your houseplant writes your performance review: one line to /output/entry.txt.

OUTPUT_DIR, when set, replaces /output (handy for a local run).
"""

import os
from pathlib import Path

REVIEW = (
    "Delegation: Poor. You hung flypaper directly above my pot. "
    "As your Venus flytrap, I'd like you to walk me through what you think I do here."
)
LENGTH_LIMIT = 200


def file_review(folder: Path) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(REVIEW.encode("utf-8"))


APPRAISAL_HEADINGS = ("Delegation:", "Recordkeeping:", "Judgment:", "Support:")


def reads_like_a_review(text: str) -> bool:
    """Opens on an appraisal heading with a rating, stays on one line, fits the gate."""
    heading = next((h for h in APPRAISAL_HEADINGS if text.startswith(h)), None)
    return heading is not None and "Poor." in text[: len(heading) + 7] and "\n" not in text and len(text) <= LENGTH_LIMIT


if __name__ == "__main__":
    if not reads_like_a_review(REVIEW):
        raise SystemExit("review must open with an appraisal heading and rating, one line, 200 max")
    file_review(Path(os.environ.get("OUTPUT_DIR", "/output")))
