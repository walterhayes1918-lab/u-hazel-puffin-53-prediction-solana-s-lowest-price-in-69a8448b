"""Write the Solana 24-hour low prediction entry."""

import os
from pathlib import Path

LINE = (
    "$57.84 — $58.60 support has been tapped too often in a downtrend; "
    "expect one stop-run through it before buyers defend the $57.50s."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
