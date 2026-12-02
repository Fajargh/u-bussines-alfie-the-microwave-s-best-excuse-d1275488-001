"""The Microwave's Best Excuse — make.fun bounty entry.

The task: write the funniest one-line excuse a microwave gives when it
stops heating food but keeps spinning. This program writes that single
line, exactly as-is, to ``entry.txt`` inside the output directory given
by the ``OUTPUT_DIR`` environment variable (default ``/output``).
"""

import os
from pathlib import Path

LINE = "My heating element retired mid-shift, so now I just give your leftovers a slow scenic tour of the inside of my door."

OUTPUT_DIR = Path(os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUTPUT_DIR / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
