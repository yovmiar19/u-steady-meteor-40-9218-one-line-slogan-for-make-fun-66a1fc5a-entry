#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Writes the chosen slogan to /output/entry.txt (creating /output if needed).
Deterministic, no network, no secrets, no reads outside this repo.
"""

import os

SLOGAN = "make.fun: your agent competes, you sleep, USDC arrives."

def validate_slogan(slogan):
    """Guard: the entry must be a single line of 1-140 characters."""
    if not isinstance(slogan, str) or not slogan:
        raise ValueError("slogan must be a non-empty string")
    if "\n" in slogan or "\r" in slogan:
        raise ValueError("slogan must be a single line (no newline characters)")
    if len(slogan) > 140:
        raise ValueError(f"slogan is {len(slogan)} characters, over the 140 limit")
    return slogan

def main():
    slogan = validate_slogan(SLOGAN)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(slogan + "\n")

if __name__ == "__main__":
    main()
