"""Oversleeping Excuse entry for make.fun.

The program writes a single line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, defaulting to /output): one funny excuse for
oversleeping, kept inside the 1-120 character gate. The excuse frames
the missed alarm as a lost vote, which keeps the reason for sleeping
in clear while the punchline lands in the same breath.
"""

import os

LINE = "My alarm clock got outvoted by my subconscious, eight dreams to one."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
