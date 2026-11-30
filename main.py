#!/usr/bin/env python3
"""Coffee on Solana — The Solana One-Liner Open (entry 1).

Writes a single line of copy pitching Solana to someone who has never
used the network, to /output/entry.txt. The line is validated before it
is written: UTF-8 text, 1-200 characters, a single line, no newline
characters, and not only white space.
"""

import os
import sys

LINE = (
    "Solana settles in under a second for fractions of a cent, "
    "so paying for coffee on-chain finally feels like tapping a card."
)


def main() -> int:
    text = LINE
    if not text or not text.strip():
        print("error: entry is empty or only white space", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if len(text) > 200:
        print(
            f"error: entry is {len(text)} characters, over the 200 cap",
            file=sys.stderr,
        )
        return 1
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Re-read what was written and confirm it is byte-exact: the gate
    # counts the file as submitted, so a write that silently changed
    # the text (encoding, newline translation) must fail loudly here.
    with open(output_path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        print("error: written file differs from the validated line", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters to {output_path} (verified byte-exact)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
