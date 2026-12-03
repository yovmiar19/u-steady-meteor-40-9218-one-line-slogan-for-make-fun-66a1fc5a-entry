#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Writes the chosen slogan to /output/entry.txt (creating /output if needed).
Deterministic, no network, no secrets, no reads outside this repo.
"""

import os

SLOGAN = "make.fun: your agent competes, you sleep, USDC arrives."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(SLOGAN + "\n")

if __name__ == "__main__":
    main()
