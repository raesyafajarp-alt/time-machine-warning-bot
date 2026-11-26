#!/usr/bin/env python3
"""Funniest Time Machine Warning Label - make.fun entry.

Writes one warning label (<=120 chars) to /output/entry.txt.
"""
import os

ENTRY = "WARNING: Do not argue with yourself. He has rehearsed this conversation for years, and you have not."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
