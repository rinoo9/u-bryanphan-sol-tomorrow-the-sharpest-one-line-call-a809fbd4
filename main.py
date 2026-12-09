"""One-line SOL price call entry for make.fun.

Writes the entry sentence to entry.txt in the MAKEFUN_OUTPUT_DIR
(or /output by default) so the judge has something to score.
"""

import os

ENTRY = (
    "SOL closes tomorrow at $65.50 as Warsh's priced-in 25bp hike "
    "frees dip buyers off the $58.58 low to chase the $64 breakout; "
    "dead below $60."
)


def main():
    # The judge reads /output/entry.txt (or MAKEFUN_OUTPUT_DIR/entry.txt
    # when the harness sets it), so the entry must be written there,
    # not just printed to stdout.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
