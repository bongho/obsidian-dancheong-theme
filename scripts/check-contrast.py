"""Fail if any text-bearing token drops below WCAG AA (4.5:1) on paper backgrounds.

Run after every color edit:  python3 scripts/check-contrast.py
"""
from __future__ import annotations

import sys

from tokens import Rgb, load

MIN_RATIO = 4.5
BACKGROUNDS = ("paper", "paper-2")
EXEMPT = {"paper", "paper-2", "paper-3", "ink-faint"}  # not used for body text


def luminance(rgb: Rgb) -> float:
    def channel(c: int) -> float:
        x = c / 255
        return x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4

    r, g, b = (channel(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a: Rgb, b: Rgb) -> float:
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def main() -> int:
    failures = 0
    for mode, tokens in load().items():
        for name, rgb in tokens.items():
            if name in EXEMPT:
                continue
            for bg in BACKGROUNDS:
                r = ratio(rgb, tokens[bg])
                flag = "OK  " if r >= MIN_RATIO else "FAIL"
                failures += r < MIN_RATIO
                print(f"{flag} {mode:5} --dc-{name:11} on --dc-{bg:7} {r:5.2f}")
    print(f"\n{failures} failure(s), threshold {MIN_RATIO}:1")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
