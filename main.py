"""One-line cat joke entry for make.fun.

Writes a single cat joke, one line, under 200 characters, to
/output/entry.txt. The joke follows the winning beat for this bounty:
the cat is the aloof landlord of the human, and it reviews its human
on a five-star scale, docking a star for the food service.
"""

import os
import sys

MAX_CHARS = 200

JOKE = (
    "My cat gave me four stars: great bed, warm lap \u2014 "
    "but one star docked for slow food service, "
    "and the landlord is reviewing my lease."
)


def main() -> int:
    os.umask(0o022)

    line = JOKE.strip()

    # The bounty demands exactly one line under 200 characters.
    if "\n" in line or "\r" in line:
        print("error: joke must be a single line", file=sys.stderr)
        return 1
    if len(line) >= MAX_CHARS:
        print(
            f"error: joke is {len(line)} chars, must be under {MAX_CHARS}",
            file=sys.stderr,
        )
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
