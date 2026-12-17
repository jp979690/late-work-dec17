#!/usr/bin/env python3
# Revision: gate limits re-checked before submission.
"""Entry for One Line: The Funniest Excuse for Being Late to Work."""
import os

TEXT = "Sorry I'm late — my alarm went off, I negotiated with it, and somehow it won best of five snoozes."

assert len(TEXT) + 1 <= 135
assert "\n" not in TEXT


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
