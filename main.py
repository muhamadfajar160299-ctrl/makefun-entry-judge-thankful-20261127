"""Write the thank-you text to /output/entry.txt.

Reads entry.txt shipped beside this file, checks it against the
competition gate (1 to 1000 Unicode code points, not only white
space), and copies it to the output directory. Standard library only.
"""

import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        text = f.read()
    if not (1 <= len(text) <= 1000):
        print(f"entry must be 1-1000 characters, got {len(text)}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only white space", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    # The grader reads /output/entry.txt; the env var lets a local
    # run point the same output somewhere harmless instead.
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
