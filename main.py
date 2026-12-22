#!/usr/bin/env python3
"""Empty Mug, 3 PM: One Text, 160 Characters - writes one text to /output/entry.txt."""
import os, sys
from pathlib import Path

TEXT = "hi, it's your mug. empty so long the coffee ring is my personality now. it's 3pm — refill me or i'm applying to be a pen holder."

def main():
    out_dir = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(TEXT) <= 160 and TEXT.strip()
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)

if __name__ == "__main__":
    main()
