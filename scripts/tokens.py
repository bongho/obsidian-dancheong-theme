"""Read the TOKENS section of theme.css. Shared by the other scripts."""
from __future__ import annotations

import re
from pathlib import Path

THEME = Path(__file__).resolve().parent.parent / "theme.css"
BLOCK = re.compile(r"\.theme-(light|dark)\s*\{([^}]*)\}")
TOKEN = re.compile(r"--dc-([a-z0-9-]+):\s*(\d+),\s*(\d+),\s*(\d+);")

Rgb = tuple[int, int, int]


def load() -> dict[str, dict[str, Rgb]]:
    """Return {"light": {name: (r, g, b)}, "dark": {...}} from the first blocks found."""
    css = THEME.read_text(encoding="utf-8")
    modes: dict[str, dict[str, Rgb]] = {}
    for mode, body in BLOCK.findall(css):
        found = {n: (int(r), int(g), int(b)) for n, r, g, b in TOKEN.findall(body)}
        if found and mode not in modes:
            modes[mode] = found
    missing = {"light", "dark"} - modes.keys()
    if missing:
        raise SystemExit(f"tokens not found for: {sorted(missing)}")
    return modes


def hex_of(rgb: Rgb) -> str:
    return "#" + "".join(f"{c:02x}" for c in rgb)
