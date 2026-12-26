#!/usr/bin/env python3
"""Blame the Robot: The Mince Pie Excuse-Off.

Writes the family robot's one-line excuse for eating the last mince pie
on Christmas morning to /output/entry.txt (falling back to ./entry.txt
when /output does not exist, e.g. a local checkout).
"""

import os
import sys

MAX_CHARS = 160

# Gran's whispered instruction, obeyed with a robot's literal-minded
# thoroughness: the safest hiding place in the house is the robot.
LINE = (
    "At 6:12 Gran whispered, 'Don't let Grandad see that pie,' "
    "so I hid it in the only room he never enters: me."
)


def validate(line: str) -> str:
    """Return the line if it satisfies the competition gate."""
    if not line or not line.strip():
        raise ValueError("the excuse must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"the excuse is {len(line)} chars, over {MAX_CHARS}")
    line.encode("utf-8")  # the gate requires UTF-8 text
    return line


def output_path() -> str:
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main() -> int:
    line = validate(LINE)
    target = output_path()
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(line)
    print(f"{len(line)} characters written to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
