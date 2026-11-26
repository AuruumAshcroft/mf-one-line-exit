"""One-line entry for make.fun: The One-Line Exit."""

import os

# A resignation letter in exactly one line.

LINE = "Dear Manager, I resign effective now. This single line is my notice, my exit interview, and the most honest work I've done here."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
