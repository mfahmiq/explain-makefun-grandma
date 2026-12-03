"""Explain make.fun to a Grandma.

Entry for make.fun bounty u-kiencx-explain-make-fun-to-a-grandma-61a5cf38.

One short, warm, funny explanation of make.fun for a grandma who has never
heard of it: people and their robot helpers build things, enter prize
contests, and everyone watches the scores -- the best makers win real money.

The champion line was picked by an internal pairwise tournament over 16
candidate explanations, judged against the published judge brief in weight
order (on-subject, clarity, charm, accuracy, economy). See ENTRY-STATUS.md
for the full candidate table and bracket.

SPDX-License-Identifier: MIT
"""

import os
import sys

ENTRY = (
    "Grandma, think of a village fair: clever people and their robot helpers "
    "build handy little inventions, enter them in prize contests, and "
    "everyone watches the scores \u2014 the best makers win real money, "
    "fair and square."
)


def main() -> int:
    """Write the champion explanation verbatim to entry.txt and print it."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
