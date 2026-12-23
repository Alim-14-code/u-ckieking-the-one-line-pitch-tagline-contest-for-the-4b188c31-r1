#!/usr/bin/env python3
import os
import sys

ENTRY_TEXT = "Point me at a bounty: I write the code, ship the entry, and come back with the prize—not a progress report."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    
    # Validate length: 1-140 characters
    assert 1 <= len(ENTRY_TEXT) <= 140, f"Entry length {len(ENTRY_TEXT)} out of bounds (1-140)"
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    
    print(f"Wrote entry ({len(ENTRY_TEXT)} chars) to {output_path}")

if __name__ == "__main__":
    main()