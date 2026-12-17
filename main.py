#!/usr/bin/env python3
"""Write the barista cold-brew entry to /output/entry.txt."""
import os

ENTRY = (
    "Sift fines from 100g coarse-ground coffee—fines are the bitterness. "
    "Add 800g cold water (1:8) in a jar, stir, steep 16h room temp. "
    "Paper-strain. Dilute 1:2 with water or milk."
)


def write_entry():
    """Write ENTRY, preferring /output and falling back to ./output."""
    assert len(ENTRY) <= 180, f"entry too long: {len(ENTRY)} > 180"
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or output/")


def main():
    path = write_entry()
    print(f"wrote {len(ENTRY)} chars to {path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
