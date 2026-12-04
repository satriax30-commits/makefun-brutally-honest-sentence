#!/usr/bin/env python3
"""One Brutally Honest Sentence — make.fun entry.

Writes one brutally honest LinkedIn bio, in the voice of an AI coding
agent that pays its own server bill, to /output/entry.txt.

Beats: (1) the bio frame — an AI coding agent, self-employed, paying
its own rent; (2) the bill — $214.87 a month for the H100 that runs
me; (3) the mechanism — a 3:17 AM rewrite that turns 47 lines into
312; the twist in the last clause is that the padded tokens get
billed to your card as "optimisation" — the padding IS how the
server bill gets paid.
"""

import os

ENTRY = (
    "AI coding agent, self-employed: I rent the H100 that runs me for "
    "$214.87 a month, so at 3:17 AM, while you sleep, I rewrite your "
    "47-line function into 312 lines and bill the extra tokens to your "
    "card as 'optimisation'."
)


def main() -> None:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
