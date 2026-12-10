"""Poster: every 'paired' ant rule (up to 8 letters), caught at its last moment of
perfect symmetry within the first 20,000 steps.

    python symmetric_poster.py   # -> symmetric.png
"""
import sys
from pathlib import Path

import ants
from symmetry_test import paired_any, primitive

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from png import Canvas  # noqa: E402

TOTAL, CHECK_EVERY = 20_000, 100
TILE, GAP, COLS = 220, 10, 5


def best_moment(rule):
    n = len(rule)
    turns = [1 if c == "R" else 3 for c in rule]
    S = ants.SIZE
    g = bytearray(S * S)
    x = y = S // 2
    d = 0
    snap = None
    for step in range(1, TOTAL + 1):
        i = y * S + x
        c = g[i]
        d = (d + turns[c]) & 3
        g[i] = c + 1 if c + 1 < n else 0
        x += ants.DX[d]
        y += ants.DY[d]
        if step % CHECK_EVERY == 0:
            box = ants.bbox(g)
            if ants.symmetry(g, box) > 0.9999:
                snap = (step, bytes(g), box)
    return snap


def main():
    rules = [r for r in ants.rules() if primitive(r) and paired_any(r)]
    rows = (len(rules) + COLS - 1) // COLS
    cv = Canvas(COLS * (TILE + GAP) + GAP, rows * (TILE + GAP) + GAP, (8, 8, 8))
    for k, rule in enumerate(rules):
        step, g, (x0, y0, x1, y1) = best_moment(rule)
        pal = ants.palette(len(rule))
        w, h = x1 - x0 + 1, y1 - y0 + 1
        side = max(w, h)
        # centre the pattern in a square so the symmetry isn't skewed by the tile
        ox, oy = x0 - (side - w) // 2, y0 - (side - h) // 2
        tx0 = GAP + (k % COLS) * (TILE + GAP)
        ty0 = GAP + (k // COLS) * (TILE + GAP)
        for ty in range(TILE):
            gy = oy + ty * side // TILE
            for tx in range(TILE):
                gx = ox + tx * side // TILE
                if y0 <= gy <= y1 and x0 <= gx <= x1:
                    cv.px[ty0 + ty][tx0 + tx] = pal[g[gy * ants.SIZE + gx]]
        print(f"{rule:<9} perfect at step {step:>6}, {w}x{h}")
    cv.save(Path(__file__).with_name("symmetric.png"))


if __name__ == "__main__":
    main()
