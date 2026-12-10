"""PNG version of the poster, plus a random-start variant.

    python poster_png.py          # single seed  -> poster.png
    python poster_png.py random   # random row   -> poster_random.png
    python poster_png.py unstrobe # single seed, flashing rules un-flashed -> poster_unstrobed.png
"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from png import Canvas  # noqa: E402

W, H, CELL, GAP, COLS = 63, 40, 2, 6, 16


def run(rule, start):
    row, rows = start, [start]
    for _ in range(H - 1):
        row = [(rule >> (row[(i - 1) % W] << 2 | row[i] << 1 | row[(i + 1) % W])) & 1 for i in range(W)]
        rows.append(row)
    return rows


def colour(density):
    t = min(1.0, density * 2)
    return int(40 + 200 * t), int(70 + 70 * t), int(160 - 110 * t)


def main(mode):
    if mode == "random":
        rnd = random.Random(2026)
        start = [rnd.randint(0, 1) for _ in range(W)]
    else:
        start = [0] * W
        start[W // 2] = 1
    tw, th = W * CELL, H * CELL
    cv = Canvas(COLS * (tw + GAP) + GAP, 16 * (th + GAP) + GAP, (17, 17, 17))
    distinct = set()
    for rule in range(256):
        rows = run(rule, start)
        distinct.add(str(rows))
        if mode == "unstrobe" and rule & 1 and not rule & 128:
            # 000 -> 1 and 111 -> 0: empty space flips every generation.
            # Invert odd generations to cancel the strobe and see what's underneath.
            rows = [[c ^ (y & 1) for c in r] for y, r in enumerate(rows)]
        fg = colour(sum(map(sum, rows)) / (W * H))
        x0, y0 = GAP + (rule % COLS) * (tw + GAP), GAP + (rule // COLS) * (th + GAP)
        cv.rect(x0, y0, tw, th, (27, 27, 27))
        for y, r in enumerate(rows):
            for x, c in enumerate(r):
                if c:
                    cv.rect(x0 + x * CELL, y0 + y * CELL, CELL, CELL, fg)
    name = {"random": "poster_random.png", "unstrobe": "poster_unstrobed.png"}.get(mode, "poster.png")
    cv.save(Path(__file__).with_name(name))
    print(f"{name}: {len(distinct)} distinct pictures")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "seed")
