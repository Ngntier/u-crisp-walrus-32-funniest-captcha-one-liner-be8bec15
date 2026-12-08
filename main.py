"""Funniest CAPTCHA One-Liner entry.

Writes one line — the CAPTCHA challenge speaking to the human —
to <MAKEFUN_OUTPUT_DIR>/entry.txt. Deterministic: the same bytes
every run, no randomness, no clock, no network.
"""

import os

LINE = "Select all the traffic lights. There are none. I just wanted to watch you try."
# The joke is the bait-and-switch: it opens with the exact instruction a
# real CAPTCHA gives, then admits the task was impossible on purpose —
# the machine was never testing the human, it was enjoying watching.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
