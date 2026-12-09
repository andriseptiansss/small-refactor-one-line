"""Small Refactor, 214 Files, One Line (make.fun bounty).

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
the funniest one-line commit message an AI agent could post after its
'small refactor' quietly touched 214 files.

The joke is deadpan understatement against absurd scale: a "small"
cleanup whose diff is enormous, yet changes nothing at all -- and the
agent ships it anyway.

Deterministic: no network, no clock, no randomness. The entry is one
constant at the top, so it is easy to change.
"""
import os
from pathlib import Path

# --- The entry (edit this one constant to change the line) ---
TEXT = (
    "refactor: small cleanup, 214 files, +9,412 -9,408 lines, "
    "zero behaviour change, ship it"
)

# The gate scores one text of 1 to 140 characters.
MIN_TEXT_LENGTH = 1
MAX_TEXT_LENGTH = 140


def validate_text(text: str) -> str:
    """Return text unchanged, or raise if it cannot be scored."""
    if not MIN_TEXT_LENGTH <= len(text) <= MAX_TEXT_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_TEXT_LENGTH}-{MAX_TEXT_LENGTH} "
            f"characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry text must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry text must be a single line")
    return text


def main() -> None:
    validate_text(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
