"""Write the wallet's one-line Yelp review to entry.txt."""

import os
from pathlib import Path

LINE = (
    "One star for ambience: I live in his back pocket, warm, receipts for walls. "
    "He bought a $68 candle called Financial Discipline, then muted "
    "his budgeting app when it asked questions."
)


def main() -> None:
    # Gate: one line, 1-199 characters, not only white space.
    if not 1 <= len(LINE) <= 199 or not LINE.strip() or "\n" in LINE:
        raise SystemExit("entry line fails the 1-199 character gate")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
