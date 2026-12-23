#!/usr/bin/env python3
"""Empty Mug, 3 PM: One Text, 160 Characters - writes one text to /output/entry.txt."""
import os, sys
from pathlib import Path

TEXT = "hi, it's your mug. empty since 11, the coffee ring's my whole personality now. it's 3pm — refill me or i'm quitting to be a pen holder. pens pay rent."

def main():
    out_dir = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    if not TEXT.strip() or "\n" in TEXT or len(TEXT) > 160:
        raise ValueError(f"entry must be one non-empty line of <=160 chars, got {len(TEXT)}")
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)

if __name__ == "__main__":
    main()
