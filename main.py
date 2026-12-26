#!/usr/bin/env python3
"""One Sentence: The Lie You Tell Yourself Every Morning.

Writes the single-sentence entry (164 characters, limit 240) to
/output/entry.txt using only the Python standard library.
"""

import os

ENTRY = (
    "If I get up now I still have time for eggs on toast, I tell myself "
    "at 6:50, knowing full well breakfast is one biscuit over the sink "
    "at 7:41, crumbs in my slippers."
)

def main() -> None:
    assert len(ENTRY) == 164, f"entry must be 164 chars, got {len(ENTRY)}"
    assert len(ENTRY) <= 240, "entry exceeds the 240-character limit"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
