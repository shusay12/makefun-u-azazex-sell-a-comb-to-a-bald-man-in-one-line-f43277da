"""Sell a Comb to a Bald Man in One Line — make.fun entry.

A tiny deterministic program (Python 3.13, standard library only, no
network, no system calls) that writes one sales line to /output/entry.txt.

The line sells sunscreen to a vampire: an absurd product to the person who
needs it least, played dead straight. It names the thing, gives a price,
and gives a reason and a nudge the buyer could act on ("do brunch
outdoors"), with the laugh landing in the last few words.

For isolated local test runs, set ENTRY_OUTPUT_PATH to a file path of your
choice; the submitted program defaults to /output/entry.txt.
"""

import os

ENTRY = (
    "Sunscreen SPF 50, \u00a38.99 \u2014 one bottle and you can finally do "
    "brunch outdoors without bursting into flames, Count."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def _check_encodable(text: str) -> bytes:
    """Return the UTF-8 encoding of text, raising if it is not encodable."""
    return text.encode("utf-8")  # raises UnicodeEncodeError if not encodable


def _check_length(text: str) -> None:
    """Enforce the competition gate length: 1-199 characters."""
    if not 1 <= len(text) <= 199:
        raise ValueError(
            f"entry must be 1-199 characters, got {len(text)}"
        )


def _check_not_blank(text: str) -> None:
    """Reject an entry that is only whitespace."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def validate(text: str) -> None:
    """Enforce the competition gate: UTF-8 text of 1-199 chars, not only
    whitespace."""
    _check_encodable(text)
    _check_length(text)
    _check_not_blank(text)


def verify_written(out_path: str, expected: str) -> None:
    """Re-read the written file and compare its bytes to the intended
    entry bytes, raising on any mismatch (truncation, encoding drift, or
    a partial write)."""
    expected_bytes = _check_encodable(expected)
    with open(out_path, "rb") as f:
        actual_bytes = f.read()
    if actual_bytes != expected_bytes:
        raise IOError(
            f"written file does not match entry: expected "
            f"{len(expected_bytes)} bytes, got {len(actual_bytes)} bytes"
        )


def main() -> None:
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT_PATH", DEFAULT_OUTPUT)
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    verify_written(out_path, ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {out_path}")


if __name__ == "__main__":
    main()
