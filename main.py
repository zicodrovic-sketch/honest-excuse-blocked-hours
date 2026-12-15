# SPDX-License-Identifier: MIT
"""Write the honest-excuse entry to /output/entry.txt.

Re-entry after round 2: the confession is now the folder of eleven
files all named final_v2, and the confidence that picked the wrong
one — a smaller, more believable failure than a crowded calendar.
"""

ENTRY = "I opened the folder, found eleven files named final_v2, and picked the wrong one with total confidence."

import os


def main():
    # Gate: 1-280 characters, exactly one line.
    if not 1 <= len(ENTRY) <= 280 or "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit(f"entry must be 1-280 chars on one line, got {len(ENTRY)} chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
