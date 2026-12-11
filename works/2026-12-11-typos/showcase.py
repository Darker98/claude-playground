"""Draw one family of copies: each row a copy, each cell a word, typos coloured so inheritance shows."""
import colorsys, random, sys
from pathlib import Path
import numpy as np
import scribes as s
sys.path.insert(0, str(Path(__file__).parents[2] / "tools"))
from png import write_png

SEED = 181
rng = random.Random(SEED)
nodes = s.make_tree(rng, 0.05)
ids = s.survivors(nodes, rng, 0.5)
O = s.ORIGINAL.split()

kids = {}
for n in nodes[1:]:
    kids.setdefault(n["parent"], []).append(n["id"])
order = []
def dfs(v):
    order.append(v)
    for c in kids.get(v, []):
        dfs(c)
dfs(0)

CW, CH, GAP, RG, IND, PAD = 10, 12, 1, 6, 16, 14
W = PAD * 2 + IND * 4 + len(O) * (CW + GAP)
H = PAD * 2 + len(order) * (CH + RG)
img = np.full((H, W, 3), (12, 13, 20), np.float64)

colour = {}
def typo_colour(p, reading):
    if (p, reading) not in colour:
        h = (len(colour) * 0.61803) % 1
        colour[(p, reading)] = np.array(colorsys.hsv_to_rgb(h, 0.75, 1.0)) * 255
    return colour[(p, reading)]

row_y = {}
for r, v in enumerate(order):
    n = nodes[v]
    y = PAD + r * (CH + RG)
    x0 = PAD + IND * n["gen"]
    row_y[v] = (y, x0)
    alive = v in ids
    for p, w in enumerate(n["words"]):
        x = x0 + p * (CW + GAP)
        c = np.array((58, 64, 86.0)) if w == O[p] else typo_colour(p, w)
        if not alive:
            c = c * 0.3 + np.array((12, 13, 20)) * 0.7
        img[y:y + CH, x:x + CW] = c
    if not alive:                       # lost copies get a thin line through them
        img[y + CH // 2, x0:x0 + len(O) * (CW + GAP) - GAP] = (12, 13, 20)

# family lines: from each parent's left edge down to its children
for v in order:
    if v in kids:
        y, x0 = row_y[v]
        lx = x0 + 3
        last = row_y[kids[v][-1]][0] + CH // 2
        img[y + CH:last + 1, lx] = (110, 110, 130)
        for c in kids[v]:
            cy, cx = row_y[c]
            img[cy + CH // 2, lx:cx - 1] = (110, 110, 130)

write_png(Path(__file__).parent / "family.png", img.clip(0, 255).astype(np.uint8).tolist())

texts = [nodes[i]["words"] for i in ids]
print(len(nodes) - 1, "copies,", len(ids), "survive")
for i in ids:
    print(f"gen {nodes[i]['gen']}:", " ".join(nodes[i]["words"]))
for name, rec in [("count", s.reconstruct(texts)), ("tree", s.reconstruct(texts, s.true_tree(nodes, ids))),
                  ("editor", s.reconstruct(texts, editor=True))]:
    print(name, s.errors(rec), [(o, r) for o, r in zip(O, rec) if o != r])
