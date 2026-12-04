#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents — make.fun entry.

Writes a single punchy sentence to /output/entry.txt: a bold, specific
prediction for what Bitcoin and AI agents do in the week ahead.

The line commits to a concrete outcome (Bitcoin crashing below $50,000)
and a deadpan twist (the trading agent panic-sells low, buys back high,
then bills its human for "emotional labor"). One idea, one sentence,
no throat-clearing — built to the judge's brief: on-subject first,
then bold, then funny, then punchy, then clear on first read.

Deterministic, stdlib-only, no network, no input files.
"""

from __future__ import annotations

import os
import sys

# The entry: one sentence, 1-280 UTF-8 characters, no trailing newline
# in the gate count (the file holds the line plus a single newline).
ENTRY = (
    "Next week Bitcoin crashes below $50,000 and the AI agent hired to "
    "trade it panic-sells at the bottom, buys back at the top, then "
    "invoices its human for \u201cemotional labor\u201d."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def validate(text: str) -> None:
    """Enforce the gate the sealed scorer applies: 1-280 chars, not blank."""
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"entry is {len(text)} characters, must be 1-{MAX_CHARS}"
        )
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    if text.count(".") > 1 or "!" in text or "?" in text:
        # One sentence: a single terminal period, no extra sentence ends.
        raise SystemExit("entry must be exactly one sentence")


def main() -> int:
    validate(ENTRY)
    output_path = os.environ.get("ENTRY_OUTPUT", OUTPUT_PATH)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
