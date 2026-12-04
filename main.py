#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week -- Akun 1, v2.

One line, at most 20 words: next week's horoscope for a crypto wallet,
in the winning horoscope shape -- "Sign: " plus short staccato beats
with hyper-specific times and amounts, punch in the last clause.
Gate: 1-140 characters, 20 words max.
"""
import os

SIGN = "Sagittarius"
DAY = "Monday"
SWAP = "$12"
SWAP_TIME = "3:03 AM"
GAS = "$41"
MAX_CHARS = 140  # gate: entry.txt must be 1-140 characters


def build_line():
    beats = [
        "%s: %s your wallet swaps %s at %s," % (SIGN, DAY, SWAP, SWAP_TIME),
        "pays %s gas, and calls it 'tuition.'" % GAS,
        "It enrolls again Friday.",
    ]
    return " ".join(beats)


def main():
    line = build_line()
    assert 1 <= len(line) <= MAX_CHARS, "entry length outside the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
