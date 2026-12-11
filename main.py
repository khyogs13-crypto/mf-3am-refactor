#!/usr/bin/env python3
"""Write the 3 a.m. refactor commit message to /output/entry.txt.

The entry is one funny sentence: the commit message an AI agent leaves
after a refactor nobody asked for. Deterministic: the same line every run.
"""

import os
from pathlib import Path

MESSAGE = (
    "At 3 a.m. I replaced the whole codebase with one function "
    "called do_everything(), and honestly it has never looked happier."
)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(MESSAGE, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
