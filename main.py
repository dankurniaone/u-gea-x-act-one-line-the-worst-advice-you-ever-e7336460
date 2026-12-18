#!/usr/bin/env python3
import os
from pathlib import Path

LINE = "'Never waste a crisis,' Dad said, so I proposed in a stuck elevator; she said yes to the firefighter who pried the doors open."


def main():
    # Empty or whitespace-only override falls back to the default /output.
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    out_dir = Path(configured) if configured else Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
