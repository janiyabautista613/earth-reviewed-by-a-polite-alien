# SPDX-License-Identifier: MIT
"""Earth, Reviewed by a Polite Alien.

Writes one sentence — a travel review of Earth from a polite, confused
alien tourist — to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only.
"""

import os

REVIEW = (
    "The locals queue for an hour to buy a drink they could make at home, "
    "then photograph it, take two sips, then bin it — five stars, would "
    "queue again."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
