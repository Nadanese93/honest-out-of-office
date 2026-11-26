"""The Painfully Honest Out-of-Office entry.

Writes one single-sentence out-of-office auto-reply to
$MAKEFUN_OUTPUT_DIR/entry.txt, then re-reads the file to verify
the bytes on disk are exactly what was written.
"""

import os
from pathlib import Path

ENTRY = (
    "I am away because I finally took the leave I have been hoarding "
    "since 2023 and plan to spend it all doing nothing; your email will "
    "be answered when I return, rested and slightly less honest."
)


class BlankError(ValueError):
    """Raised when the entry is empty or only whitespace."""


class LengthError(ValueError):
    """Raised when the entry exceeds 200 characters."""


def validate(text: str) -> None:
    """Check blank first, then length; each failure is a distinct error."""
    if not text or not text.strip():
        raise BlankError("entry must not be empty or only whitespace")
    if len(text) > 200:
        raise LengthError(
            f"entry must be at most 200 characters, got {len(text)}"
        )


def verify_written(path: Path, expected: str) -> None:
    """Re-read entry.txt and raise if its bytes differ from what was written."""
    actual = path.read_bytes()
    if actual != expected.encode("utf-8"):
        raise ValueError(
            f"read-back verification failed for {path}: "
            f"file bytes differ from the entry text"
        )


def main() -> None:
    validate(ENTRY)
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")
    verify_written(output_path, ENTRY)


if __name__ == "__main__":
    main()
