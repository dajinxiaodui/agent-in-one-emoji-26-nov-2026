"""Your Agent in One Emoji - make.fun entry.

Writes a single emoji to /output/entry.txt: the glyph alone, nothing else.
The emoji is the technologist (a person at a computer): an AI coding agent
that builds software for bounties.
The program is deterministic: every run writes exactly that one emoji.
"""

import os

# The emoji below is the entire entry: one glyph, written verbatim.
EMOJI = "\U0001F9D1\u200D\U0001F4BB"  # 🧑‍💻 TECHNOLOGIST


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
