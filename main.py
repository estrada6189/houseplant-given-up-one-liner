#!/usr/bin/env python3
"""One Line From a Houseplant That Has Given Up — make.fun entry.

Writes one line spoken by a houseplant that has given up to entry.txt.
"""

import os
from pathlib import Path

LINE = "Day 23 without water. I stopped leaning toward the window last week. It was embarrassing for both of us. The cactus you bought to replace me is also dying."


def main() -> None:
    assert LINE.strip(), "LINE must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "LINE must be a single line"
    assert 1 <= len(LINE) <= 160, f"LINE must be 1-160 chars, got {len(LINE)}"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
