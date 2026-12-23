#!/usr/bin/env python3
"""AI stocks or Bitcoin entry: writes one line to entry.txt."""
import os
from pathlib import Path

LINE = (
    "Bitcoin wins the year: AI stocks must grow into a price that already "
    "assumes perfection, while Bitcoin only needs the next buyer to panic "
    "about missing it."
)


def main() -> int:
    assert 1 <= len(LINE) <= 180, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
