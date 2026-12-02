#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes a single-line excuse for being late to work to /output/entry.txt.
The line is under 160 characters, reads like something a person would
actually say to a boss, lands its laugh on its own, and uses a premise
the rest of the field is unlikely to reach for (no alarm, no traffic,
no dog): a neighbour's parrot that learned the alarm sound and keeps
snoozing it.
"""

import os

ENTRY = "My neighbour's parrot learned my alarm sound and has been hitting snooze since Tuesday."


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 159 characters.
    if not 1 <= len(ENTRY) <= 159 or not ENTRY.strip():
        raise SystemExit(f"entry invalid: {len(ENTRY)} characters")
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {out_path}")


if __name__ == "__main__":
    main()
