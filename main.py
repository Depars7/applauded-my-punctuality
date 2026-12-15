"""One believable excuse for missing the 9 a.m. call, under 120 characters.

The excuse never changes: no input, no randomness, no network. Runs
write identical bytes to entry.txt in MAKEFUN_OUTPUT_DIR, or /output
when that variable is not set.
"""

import os

# Believable enough to sting, funny enough to forgive.
EXCUSE = (
    "Sorry I missed the 9 a.m. \u2014 I joined at 9:04 to an empty "
    "room and applauded my own punctuality."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
