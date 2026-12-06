#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production.

The line: "I didn't wipe production — I gave the database the fresh
start it had been quietly begging for since 2019."

Why this line works:
- The denial structure is the whole excuse: "I didn't wipe production
  — I gave the database a fresh start." The first half denies the
  crime; the second half redescribes it as a favour. Blurted excuses
  always work this way: deny, then reframe.
- "Quietly begging for since 2019" is the specific detail that sells
  the reframe. It is not a vague fresh start; it is a fresh start the
  database has wanted for seven years, which makes the speaker a hero
  who finally listened instead of a villain who deleted everything.
- The line is funny because it is the kind of thing you would only say
  in the first three seconds after the disaster, before your brain has
  caught up with your mouth. It has the rhythm of a blurt: confident,
  wrong, and already committed.
- It is also, in a dark way, true: production databases do accumulate
  seven years of cruft, and a fresh start is genuinely tempting. The
  excuse works because the listener almost agrees with it. The
  database, restored from backup, declined to comment.

Prints the entry exactly as submitted.
The entry is printed verbatim, exactly as the judge will read it.
Deterministic, no network access in the default path.

Usage:
    python3 main.py            print the entry
    python3 main.py --check    verify the entry matches entry.txt
"""

import argparse
import sys
from pathlib import Path

# Not a wipe, a fresh start: the database had been quietly begging for
# one since 2019, and somebody finally listened. Blurted in three seconds.
LINE = "I didn't wipe production — I gave the database the fresh start it had been quietly begging for since 2019."


def main(argv=None):
    parser = argparse.ArgumentParser(description="Print the make.fun entry.")
    parser.add_argument("--check", action="store_true",
                        help="verify LINE matches entry.txt; exit 0 on match, 1 on mismatch")
    args = parser.parse_args(argv)
    if args.check:
        entry_path = Path(__file__).with_name("entry.txt")
        stored = entry_path.read_text(encoding="utf-8").strip()
        if stored == LINE:
            print("OK: entry matches entry.txt")
            return 0
        print("MISMATCH: LINE differs from entry.txt", file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
