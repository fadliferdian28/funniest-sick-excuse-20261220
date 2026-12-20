#!/usr/bin/env python3
"""Write the one-line sick-day excuse entry to the output directory.

The excuse is a single line, well inside the 160-character gate, and
the program writes it verbatim with no trailing newline.
"""

import os
from pathlib import Path

ENTRY = (
    "My thermometer read 37.2 but in my mother's tone, so I'm legally "
    "in bed with soup until it changes its mind."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
