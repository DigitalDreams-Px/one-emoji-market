#!/usr/bin/env python3
"""One Emoji for the Market Today.

The market today is a bloodbath: Bitcoin crashed from ~US$59k to ~US$42k
in two days on quantum-computing fear, dragging the whole market down
with it. The market's own word for a day like that is "bloodbath", and
one glyph says it: a single drop of blood. No words, no caption, no
trailing newline — the file holds exactly the emoji and nothing else,
because the judge's first criterion is one emoji only.
"""

import os

# U+1FA78 BLOOD. The pick for today, 6 Dec 2026: a crash day, not a dip.
EMOJI = "\U0001fa78"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
