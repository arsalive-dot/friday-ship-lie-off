#!/usr/bin/env python3
"""The Friday Ship Lie-Off entry.

Writes the chosen one-liner to /output/entry.txt.
"""
import os

LINE = "Nobody deploys on Fridays except me, I already told standup it's live, so the rollback plan is me checking Slack from the pub on Saturday."
# 138 characters: inside the 140-character cap with two to spare, so the
# line keeps its full length even if the gate counts a trailing byte.


def main():
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.replace(tmp, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
