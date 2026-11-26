#!/usr/bin/env python3
"""The Dog Reviews the Mailman — make.fun entry.

Writes one funny one-line review, in the dog's own voice, to
/output/entry.txt. Stdlib only, deterministic: every run writes the
same bytes.
"""

import os

REVIEW = (
    "One star. He throws paper at my house every day, then runs away "
    "screaming like I own the place. Which, to be fair, I do."
)


def main() -> None:
    # The gate refuses anything over 200 characters, so fail loudly
    # here rather than shipping an invalid entry.
    if not 1 <= len(REVIEW) <= 200 or "\n" in REVIEW:
        raise SystemExit("review must be one line of 1-200 characters")
    # The harness mounts /output for the entry text; create it if the
    # sandbox left it out so the write never fails on a missing dir.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
