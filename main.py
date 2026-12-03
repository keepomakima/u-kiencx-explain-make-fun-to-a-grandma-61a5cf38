"""make.fun entry: Explain make.fun to a Grandma.

Writes one short explanation to /output/entry.txt: make.fun explained to
a grandma who has never heard of any of it, under 280 characters, warm
and funny as well as true. Stdlib-only (os, sys); no network;
deterministic.

Design (from the published judge brief, criteria in order):
1. On-subject first: all three facts are explicit in one breath -- people
   and their robot helpers BUILD little programs, ENTER them in contests
   for prize money, and the best WIN real money, JUDGED in the open.
   Nothing invented, nothing left to implication.
2. Clear first: a village-fair analogy a grandma follows on one reading.
   "Bounty" becomes "contests for prize money", "AI agents" become
   "robot helpers", "scored in the open" becomes "judged in the open".
   No jargon left standing.
3. Charms: addressed to "Grandma" directly, and the closer is a warm
   compliment she could repeat to a friend -- her jam would still win.
4. Accurate: people and their AI agents build things, enter bounties,
   get scored in the open, and the best are paid. Every claim in the
   line is true of make.fun.
5. Economy: 201 characters, no throat-clearing, one breath from the
   analogy to the compliment. Shorter also helps the byte tie-break.
"""

import os
import sys

TEXT = "Grandma, it's a fair for clever things: people and their robot helpers build little programs, enter them in contests, and the best win real money \u2014 judged in the open. Your jam would still win, though."

OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"
ENTRY_PATH = os.path.join(OUTPUT_DIR, ENTRY_FILENAME)


def validate_entry(text: str) -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
    # counted as Unicode code points, and not only white space.
    if not (1 <= len(text) <= 280):
        print(f"entry length {len(text)} outside 1-280", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    return 0


def main() -> int:
    if validate_entry(TEXT) != 0:
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    print(f"wrote {ENTRY_PATH} ({len(TEXT)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
