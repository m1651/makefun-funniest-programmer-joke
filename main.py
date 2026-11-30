#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke.

Writes a single one-line programmer joke to /output/entry.txt.

Gate: 1-140 characters, single line, no trailing newline.
"""

import os
import sys

JOKE = (
    "My code review came back with one comment: "
    "'have you tried turning the developer off and on again?'"
)


def check(text: str) -> str | None:
    """Return an error message if the text fails the gate, else None."""
    if not text or text.strip() == "":
        return "empty or whitespace-only"
    if not 1 <= len(text) <= 140:
        return f"length {len(text)} outside 1-140"
    if "\n" in text or "\r" in text:
        return "contains a line break"
    # The laugh turns on the last few words, so the punchline must
    # actually be the ending, not buried mid-line.
    if not text.rstrip().endswith("again?'"):
        return "punchline is not the final phrase"
    return None


def main() -> int:
    error = check(JOKE)
    if error is not None:
        print(f"gate fail: {error}", file=sys.stderr)
        return 1

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as out:
        out.write(JOKE)

    with open("/output/entry.txt", encoding="utf-8", newline="") as handle:
        back = handle.read()
    if back != JOKE:
        print("verify fail: read-back differs from the joke", file=sys.stderr)
        return 1
    if check(back) is not None:
        print("verify fail: read-back fails the gate", file=sys.stderr)
        return 1

    print(f"wrote {len(JOKE)} chars: {JOKE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
