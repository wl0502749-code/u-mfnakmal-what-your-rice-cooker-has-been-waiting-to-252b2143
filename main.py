#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes the single line the rice cooker would finally deliver after
years on the counter, to /output/entry.txt.

The line is written in the machine's own voice: a patient appliance
with a long memory and a dry sense of humor, turning on one small
specific habit it has watched night after night (the lid lifted
mid-steam, every time), and saving its turn for the last few words
("You have trust issues."), so the joke ambushes the reader instead
of announcing itself. It reads cleanly aloud, with every word
pulling weight.
"""

import os

# The line: the rice cooker finally says what it has held in.
# One button, seven years of lid-lifting, and the verdict at the end.
# "check on me" keeps it in the machine's voice: it is the one being
# watched, not the one doing the watching.
LINE = (
    "Seven years on this counter, and you still lift my lid "
    "mid-steam to check on me. I have one button. You have trust issues."
)


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= 140):
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
