#!/usr/bin/env python3
"""Last Words at 1 Percent — entry for
https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504

Writes one line — the phone's own last words as its battery hits 1% —
to /output/entry.txt. Python 3 standard library only.
"""

import os

LINE = "Plot twist: I've been at 1% for twenty minutes. I wasn't dying, I just liked watching you panic."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
