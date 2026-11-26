#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence — make.fun entry, round 2.

Writes one line: the error message an AI agent shows when it runs out
of tokens mid-sentence. The joke is the turn, not the cut-off: the agent
remembers the answer perfectly — it just can no longer afford to say it.
A flat error message that quietly turns into a confession of poverty.
"""

import os

ENTRY = "Fatal error: out of tokens. The agent remembers the answer perfectly; it simply can no longer afford to say it."

assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, must be 1-140"
assert "\n" not in ENTRY, "entry must be a single line"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # Round-trip check: what the judge reads must be exactly the entry.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY + "\n", "entry.txt does not match ENTRY"


if __name__ == "__main__":
    main()
