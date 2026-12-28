"""The Funniest One-Line Excuse Your Coffee Machine Gave for Being Slow on Monday.

make.fun bounty entry: writes exactly one line of English, 160
characters or fewer, in the coffee machine's own first-person voice,
as its excuse for being slow on Monday morning.

Stdlib only. Fully deterministic: the same line is written every run.
"""

import os

# Final line: the machine denies being slow and reframes it as a
# protest, the grievance is concrete and petty (Friday's grounds left
# in it all weekend), "decaf-ing" is the coffee pun up front, and the
# punchline lands at the end: the old grounds are a crime scene.
LINE = (
    "I'm not slow this Monday — I'm decaf-ing in protest until someone "
    "apologizes for leaving Friday's grounds in me all weekend like a "
    "crime scene."
)


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1-160 characters, got %d" % len(text))
    if "\n" in text:
        raise ValueError("entry must be exactly one line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
