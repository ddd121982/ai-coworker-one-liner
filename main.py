#!/usr/bin/env python3
"""Write the competition one-liner to /output/entry.txt.

Entry for the AI Coworker One-Liner Sprint: one short line about working
with an AI coworker. Chosen for a single twist (the AI treats its human
as the intern) and a concrete closing image, no explanation attached.
"""

import os

LINE = "My AI coworker asked HR if I was the intern."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
