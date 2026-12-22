"""One line: the Christmas tree's complaint on Christmas morning.

Writes a single line (at most 200 characters) to entry.txt in the
output directory named by $MAKEFUN_OUTPUT_DIR, or /output otherwise.
"""

import os

LINE = (
    "Thanks for the water bowl last filled on the 9th — I've held your "
    "crooked star, 312 lights and 87 ornaments for 24 nights, and this "
    "morning my only present is the cat snoring in my branches."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
