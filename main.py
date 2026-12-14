"""The Funniest Excuse You Overslept With — one text to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

TEXT = 'My 6 a.m. alarm met my 2 a.m. confidence, and confidence won by knockout.'


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
