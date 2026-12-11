#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Writes one deterministic line (1-199 characters) to /output/entry.txt:
a four-star Yelp-style review of the owner, from the dog's point of view:
the rating up front, the complaints, and the toast crust that keeps him
coming back. No network, no randomness, no clock: same line every run.
"""

import os

LINE = (
    "★★★★☆ Would renew my lease. Breakfast runs late, the vacuum still "
    "has a job, and the vet is sold as a surprise car ride — but he saves "
    "me his toast crust and apologizes to my tail."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 199 characters, not only white space.
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert LINE.strip(), "line must not be only white space"
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        target = os.path.join("output", "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
