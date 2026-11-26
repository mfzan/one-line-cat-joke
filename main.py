"""One-line cat joke entry for make.fun.

Writes a single cat joke, one line, under 200 characters, to
/output/entry.txt. The joke follows the winning beat for this bounty:
the cat is the aloof landlord of the human, and it reviews its human
on a five-star scale, docking a star for the food service.
"""

import os
import sys

MAX_CHARS = 200

# The joke is assembled from three beats so each one can be checked
# on its own: the rating, the praise, then the docked star.
SEGMENTS = [
    "My cat gave me four stars: great bed, warm lap",
    "but one star docked for slow food service,",
    "and the landlord is reviewing my lease.",
]

SEPARATOR = " \u2014 "  # em dash joins the praise to the verdict


def build_joke() -> str:
    """Join the beats into the single entry line."""
    line = SEGMENTS[0] + SEPARATOR + " ".join(SEGMENTS[1:])
    return " ".join(line.split())  # collapse any accidental double space


def validate(line: str) -> None:
    """Fail loudly unless the line is one line under the char cap."""
    if "\n" in line or "\r" in line:
        raise ValueError("joke must be a single line")
    if len(line) >= MAX_CHARS:
        raise ValueError(
            f"joke is {len(line)} chars, must be under {MAX_CHARS}"
        )
    words = line.split()
    if len(words) < 10:
        raise ValueError("joke is suspiciously short: only "
                         f"{len(words)} words")
    if line != line.strip():
        raise ValueError("joke has leading or trailing whitespace")


def main() -> int:
    os.umask(0o022)

    line = build_joke()
    try:
        validate(line)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # The grader collects outputs as another user: the file itself
    # must be world-readable. Never chmod the /output directory
    # (it is root-owned); only the file.
    os.chmod("/output/entry.txt", 0o644)

    print(f"wrote {len(line)}-char joke to /output/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
