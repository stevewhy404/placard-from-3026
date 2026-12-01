#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes a single deadpan museum wall card sentence to /output/entry.txt
(1-280 chars, UTF-8).
"""

import os

SENTENCE = "Recovered from a 2026 living room, this remote control was aimed at the television to change channels, vanished down the side of the sofa at least once a week, and was revived by shaking its batteries until someone finally bought new ones."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
