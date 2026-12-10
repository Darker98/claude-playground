"""Langton's ant, generalised: run every L/R rule string up to a length, then look.

The ant stands on a grid where every cell has a colour 0..n-1 (all start at 0).
Each step: read the cell's colour c, turn left or right as rule[c] says,
bump the cell's colour to (c+1) % n, step forward. "RL" is the classic ant.

    python ants.py              # gallery.png + results.txt
"""
import sys
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from png import Canvas  # noqa: E402

SIZE = 512             # grid is SIZE x SIZE; the ant starts in the middle
STEPS = 150_000
MAX_LEN = 8
HERE = Path(__file__).parent

# direction 0=up 1=right 2=down 3=left
DX = (0, 1, 0, -1)
DY = (-1, 0, 1, 0)


def rules():
    """All L/R strings of length 2..MAX_LEN, skipping ones that are uninteresting or duplicates.

    - all-L or all-R: the ant just spins in a small square
    - mirror images (swap every L and R) draw the same picture flipped, so keep one
    - rotations aren't equivalent (colour 0 is special: it's the background), so they stay
    """
    seen = set()
    for n in range(2, MAX_LEN + 1):
        for letters in product("LR", repeat=n):
            r = "".join(letters)
            if len(set(r)) == 1:
                continue
            mirror = r.translate(str.maketrans("LR", "RL"))
            if mirror in seen:
                continue
            seen.add(r)
            yield r


def run(rule):
    n = len(rule)
    turns = [1 if c == "R" else 3 for c in rule]
    grid = bytearray(SIZE * SIZE)
    x = y = SIZE // 2
    d = 0
    for step in range(STEPS):
        i = y * SIZE + x
        c = grid[i]
        d = (d + turns[c]) & 3
        grid[i] = c + 1 if c + 1 < n else 0
        x += DX[d]
        y += DY[d]
        if not (0 <= x < SIZE and 0 <= y < SIZE):
            return grid, step + 1, True
    return grid, STEPS, False


def bbox(grid):
    xs, ys = [], []
    for y in range(SIZE):
        row = grid[y * SIZE:(y + 1) * SIZE]
        if any(row):
            ys.append(y)
            nz = [x for x, v in enumerate(row) if v]
            xs += (nz[0], nz[-1])
    if not ys:
        return SIZE // 2, SIZE // 2, SIZE // 2, SIZE // 2
    return min(xs), min(ys), max(xs), max(ys)


def symmetry(grid, box):
    """Best mirror-symmetry score of the pattern in its bounding box (1.0 = perfectly symmetric)."""
    # Mirror lines go through the bounding box's centre. Using box-local
    # coordinates (u, v) in [0, w) x [0, h), the mirrors are simple:
    #   vertical line:   (u, v) -> (w-1-u, v)
    #   horizontal line: (u, v) -> (u, h-1-v)
    #   diagonals (square boxes only): (u, v) -> (v, u) and (w-1-v, h-1-u)
    # A cell counts as matched if its mirror cell has the same colour.
    x0, y0, x1, y1 = box
    w, h = x1 - x0 + 1, y1 - y0 + 1

    def at(u, v):
        return grid[(y0 + v) * SIZE + x0 + u]

    live = [(u, v, at(u, v)) for v in range(h) for u in range(w) if at(u, v)]
    if not live:
        return 0.0
    mirrors = [lambda u, v: (w - 1 - u, v), lambda u, v: (u, h - 1 - v)]
    if w == h:
        mirrors += [lambda u, v: (v, u), lambda u, v: (w - 1 - v, h - 1 - u)]
    best = 0.0
    for m in mirrors:
        same = sum(1 for u, v, c in live if at(*m(u, v)) == c)
        best = max(best, same / len(live))
    return best


def palette(n):
    # colour 0 is background; the rest run from deep blue to warm orange
    lo, hi = (50, 80, 170), (240, 140, 50)
    cols = [(17, 17, 17)]
    for k in range(1, n):
        t = (k - 1) / max(1, n - 2)
        cols.append(tuple(int(a + (b - a) * t) for a, b in zip(lo, hi)))
    return cols


def main():
    results = []
    rs = list(rules())
    print(f"{len(rs)} rules")
    TILE, GAP, COLS = 120, 6, 16
    rows_n = (len(rs) + COLS - 1) // COLS
    cv = Canvas(COLS * (TILE + GAP) + GAP, rows_n * (TILE + GAP) + GAP, (8, 8, 8))
    for k, rule in enumerate(rs):
        grid, steps, escaped = run(rule)
        box = bbox(grid)
        w, h = box[2] - box[0] + 1, box[3] - box[1] + 1
        sym = 0.0 if escaped else symmetry(grid, box)
        results.append((rule, steps, escaped, w, h, sym))
        # draw the pattern scaled into its tile (nearest neighbour, keep aspect)
        pal = palette(len(rule))
        scale = max(w, h) / TILE
        tx0 = GAP + (k % COLS) * (TILE + GAP)
        ty0 = GAP + (k // COLS) * (TILE + GAP)
        for ty in range(TILE):
            for tx in range(TILE):
                gx = box[0] + int(tx * scale)
                gy = box[1] + int(ty * scale)
                if gx <= box[2] and gy <= box[3]:
                    cv.px[ty0 + ty][tx0 + tx] = pal[grid[gy * SIZE + gx]]
        if k % 32 == 0:
            print(f"  {k}/{len(rs)}", flush=True)
    cv.save(HERE / "gallery.png")
    with open(HERE / "results.txt", "w") as f:
        f.write("rule      steps    escaped  width height  symmetry\n")
        for rule, steps, escaped, w, h, sym in results:
            f.write(f"{rule:<9} {steps:>7}  {str(escaped):<7} {w:>5} {h:>6}  {sym:8.3f}\n")


if __name__ == "__main__":
    main()
