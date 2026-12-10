"""Why exactly one mirror line? Check every step, and at each moment of perfect
symmetry record which mirror works, where its line sits relative to the start
square, and where the ant is and which way it faces.
"""
from collections import Counter

import ants
from symmetry_test import paired_any, primitive

S = ants.SIZE
START = S // 2
DIRS = "URDL"


def mirrors_that_work(g, box):
    """Return the mirror lines (through the box centre) under which the pattern is perfect."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0 + 1, y1 - y0 + 1
    live = [(x, y, g[y * S + x]) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) if g[y * S + x]]
    tests = {
        "vertical": lambda x, y: (x0 + x1 - x, y),
        "horizontal": lambda x, y: (x, y0 + y1 - y),
    }
    if w == h:
        tests["diag \\"] = lambda x, y: (x0 + (y - y0), y0 + (x - x0))
        tests["diag /"] = lambda x, y: (x1 - (y - y0), y1 - (x - x0))
    return [name for name, m in tests.items()
            if all(g[m(x, y)[1] * S + m(x, y)[0]] == c for x, y, c in live)]


def probe(rule, total=8000, start_dir=0):
    n = len(rule)
    turns = [1 if c == "R" else 3 for c in rule]
    g = bytearray(S * S)
    x = y = START
    d = start_dir
    events = []
    for step in range(1, total + 1):
        i = y * S + x
        c = g[i]
        d = (d + turns[c]) & 3
        g[i] = c + 1 if c + 1 < n else 0
        x += ants.DX[d]
        y += ants.DY[d]
        box = ants.bbox(g)
        if (box[2] - box[0]) < 6:      # ignore tiny early patterns
            continue
        found = mirrors_that_work(g, box)
        if found:
            # where the mirror line sits, relative to the start square (in half-cells)
            axis_x2 = box[0] + box[2] - 2 * START
            axis_y2 = box[1] + box[3] - 2 * START
            events.append((step, tuple(found), axis_x2, axis_y2, x - START, y - START, DIRS[d]))
    return events


def main():
    for rule in [r for r in ants.rules() if primitive(r) and paired_any(r)]:
        ev = probe(rule)
        kinds = Counter(e[1] for e in ev)
        axes = Counter((e[1], e[2] if e[1] == ("vertical",) else e[3]) for e in ev)
        ant_on = Counter((e[4], e[5], e[6]) for e in ev)
        print(f"{rule:<9} perfect {len(ev):4}x  mirrors={dict(kinds)}  axis(half-cells from start)={dict(axes)}")
        print(f"{'':9} ant at (dx,dy,facing): {ant_on.most_common(4)}")


if __name__ == "__main__":
    main()
