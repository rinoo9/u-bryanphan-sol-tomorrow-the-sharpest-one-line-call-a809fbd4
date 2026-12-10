#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

make.fun bounty entry: one sharp one-line call on where SOL closes
tomorrow, with the reason and the level that kills the call.

The entry line is written to entry.txt in the output directory so the
judge has something to score.
"""

import os

ENTRY = (
    "SOL closes tonight at $60.20 as the Fed's unanimous 25bp hike "
    "and two more 2027 rises in the dots keep buyers sidelined "
    "under $62; dead below $59.50."
)

# A close under $59.50 invalidates the call outright.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
