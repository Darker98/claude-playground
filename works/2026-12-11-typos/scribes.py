"""Scribes copy a text with typos down a family tree. Then: recover the lost original from survivors."""
import random
from collections import Counter

ORIGINAL = ("Copy this carefully. Every letter you change will be copied again by someone who "
            "trusts you, and by someone who trusts them, long after you have stopped being able "
            "to explain what you meant. If you are unsure of a word, write it as you found it, "
            "not as you think it should be.")

ROWS = ["qwertyuiop", "asdfghjkl", "zxcvbnm"]
NEAR = {}
for r, row in enumerate(ROWS):
    for c, ch in enumerate(row):
        # the rows are staggered: the row above sits half a key right, the row below half a key left
        spots = [(r, c - 1), (r, c + 1), (r - 1, c), (r - 1, c + 1), (r + 1, c - 1), (r + 1, c)]
        NEAR[ch] = [ROWS[rr][cc] for rr, cc in spots if 0 <= rr < 3 and 0 <= cc < len(ROWS[rr])]


def typo_word(w, rng):
    """One slip somewhere in a word: wrong neighbouring key, dropped, doubled, or swapped letter."""
    letters = [i for i, ch in enumerate(w) if ch.isalpha()]
    if not letters:
        return w
    i = rng.choice(letters)
    kind = rng.choice(["near", "drop", "double", "swap"])
    ch = w[i]
    if kind == "near" and ch.lower() in NEAR:
        k = rng.choice(NEAR[ch.lower()])
        return w[:i] + (k.upper() if ch.isupper() else k) + w[i + 1:]
    if kind == "drop" and len(letters) > 1:
        return w[:i] + w[i + 1:]
    if kind == "swap" and i + 1 < len(w) and w[i + 1].isalpha() and w[i + 1] != ch:
        return w[:i] + w[i + 1] + ch + w[i + 2:]
    return w[:i] + ch + w[i:]          # double


def copy(words, rng, rate):
    return [typo_word(w, rng) if rng.random() < rate else w for w in words]


def make_tree(rng, rate, depth=4):
    """Returns nodes: list of dicts {id, parent, words}. Node 0 is the original."""
    nodes = [{"id": 0, "parent": None, "words": ORIGINAL.split(), "gen": 0}]
    frontier = [0]
    for gen in range(1, depth + 1):
        nxt = []
        for p in frontier:
            kids = 3 if gen == 1 else rng.choice([0, 1, 1, 2, 2, 3])
            for _ in range(kids):
                n = {"id": len(nodes), "parent": p, "words": copy(nodes[p]["words"], rng, rate), "gen": gen}
                nodes.append(n)
                nxt.append(n["id"])
        frontier = nxt
    return nodes


def survivors(nodes, rng, keep=0.5):
    """Each copy (never the original) survives with some chance."""
    return [n["id"] for n in nodes[1:] if rng.random() < keep]


def dist(a, b):
    return sum(x != y for x, y in zip(a, b))


def upgma(texts, merge=0.0):
    """Family tree from pairwise word differences, joining the closest groups first.
    Leaves are indices; groups are tuples. A join that happens within `merge` words of the
    join above it is flattened into that one, so near-simultaneous branches stay side by side."""
    tree = {i: i for i in range(len(texts))}          # cluster id -> subtree
    size = {i: 1 for i in tree}
    height = {i: 0.0 for i in tree}
    d = {(i, j): dist(texts[i], texts[j]) for i in tree for j in tree if i < j}
    nid = len(texts)
    while len(tree) > 1:
        i, j = min(d, key=d.get)
        h = d.pop((i, j)) / 2
        parts = []
        for k in (i, j):
            t = tree.pop(k)
            if isinstance(t, tuple) and h - height[k] <= merge:
                parts.extend(t)
            else:
                parts.append(t)
        for k in tree:
            dik = d.pop((min(i, k), max(i, k)))
            djk = d.pop((min(j, k), max(j, k)))
            d[(k, nid)] = (dik * size[i] + djk * size[j]) / (size[i] + size[j])
        tree[nid], size[nid], height[nid] = tuple(parts), size[i] + size[j], h
        nid += 1
    return next(iter(tree.values()))


def fitch(tree, texts, pos):
    """Parsimony: the set of readings a subtree's ancestor most likely had at one word position."""
    if isinstance(tree, int):
        return {texts[tree][pos]}
    sets = [fitch(t, texts, pos) for t in tree]
    votes = Counter(r for st in sets for r in st)     # one vote per branch, not per copy
    top = max(votes.values())
    return {r for r, v in votes.items() if v == top}


def by_counting(texts):
    return [Counter(t[p] for t in texts).most_common(1)[0][0] for p in range(len(texts[0]))]


def by_tree(tree, texts):
    out = []
    for p in range(len(texts[0])):
        s = fitch(tree, texts, p)
        if len(s) == 1:
            out.append(next(iter(s)))
        else:           # the tree can't decide: fall back to counting among its candidates
            c = Counter(t[p] for t in texts if t[p] in s)
            out.append(c.most_common(1)[0][0])
    return out


def true_tree(nodes, ids):
    """The real family tree restricted to the survivors, as nested tuples of survivor indices."""
    index = {nid: k for k, nid in enumerate(ids)}
    kids = {}
    for n in nodes[1:]:
        kids.setdefault(n["parent"], []).append(n["id"])

    def build(nid):
        parts = []
        if nid in index:
            parts.append(index[nid])
        for c in kids.get(nid, []):
            b = build(c)
            if b is not None:
                parts.append(b)
        if not parts:
            return None
        return parts[0] if len(parts) == 1 else tuple(parts)
    return build(0)


def errors(rec):
    return dist(rec, ORIGINAL.split())


def nj(texts, eps=0.25):
    """Neighbour joining (no assumption that copies are equally far from the original),
    rooted at the midpoint of the longest path, with zero-length branches collapsed."""
    n = len(texts)
    D = {(i, j): float(dist(texts[i], texts[j])) for i in range(n) for j in range(n)}
    active = list(range(n))
    adj = {i: {} for i in range(n)}
    nid = n
    while len(active) > 2:
        m = len(active)
        S = {i: sum(D[(i, k)] for k in active) for i in active}
        i, j = min(((a, b) for x, a in enumerate(active) for b in active[x + 1:]),
                   key=lambda p: (m - 2) * D[p] - S[p[0]] - S[p[1]])
        li = max(0.0, 0.5 * D[(i, j)] + (S[i] - S[j]) / (2 * (m - 2)))
        lj = max(0.0, D[(i, j)] - li)
        u = nid; nid += 1
        adj[u] = {i: li, j: lj}
        adj[i][u] = li; adj[j][u] = lj
        for k in active:
            if k not in (i, j):
                D[(u, k)] = D[(k, u)] = 0.5 * (D[(i, k)] + D[(j, k)] - D[(i, j)])
        D[(u, u)] = 0.0
        active = [k for k in active if k not in (i, j)] + [u]
    a, b = active
    adj[a][b] = adj[b][a] = max(0.0, D[(a, b)])

    def far(start):
        best, seen, stack = (0.0, start, [start]), {start}, [(start, 0.0, [start])]
        while stack:
            v, dv, path = stack.pop()
            if dv > best[0] and v < n:
                best = (dv, v, path)
            for w, l in adj[v].items():
                if w not in seen:
                    seen.add(w); stack.append((w, dv + l, path + [w]))
        return best
    _, x, _ = far(0)
    total, y, path = far(x)
    # walk to the halfway point and put the root there
    half, acc = total / 2, 0.0
    for p, q in zip(path, path[1:]):
        l = adj[p][q]
        if acc + l >= half:
            r = nid
            adj[r] = {p: half - acc, q: acc + l - half}
            del adj[p][q], adj[q][p]
            adj[p][r] = half - acc; adj[q][r] = acc + l - half
            break
        acc += l

    def build(v, parent):
        parts = []
        for w, l in adj[v].items():
            if w == parent:
                continue
            sub = build(w, v)
            if l < eps and isinstance(sub, tuple):
                parts.extend(sub)        # no typo separates them: siblings, not a sub-family
            else:
                parts.append(sub)
        if v < n:
            if not parts:
                return v
            parts.append(v)
        return parts[0] if len(parts) == 1 else tuple(parts)
    return build(r, None)


def _known():
    """Every word I'd written in this playground before this piece: an imperfect dictionary."""
    import glob, re
    from pathlib import Path
    root = Path(__file__).parents[2]
    words = set()
    for f in list(root.glob("*.md")) + list(root.glob("works/*/*.md")):
        if "typos" not in str(f):
            words |= {w.lower() for w in re.findall(r"[A-Za-z']+", f.read_text(encoding="utf-8"))}
    return words


KNOWN = _known()


def is_word(reading):
    import re
    core = re.sub(r"[^A-Za-z']", "", reading).lower()
    return core in KNOWN


def editor_filter(texts):
    """Blank out readings that aren't words, where some copy has a real word at that spot."""
    out = [list(t) for t in texts]
    for p in range(len(texts[0])):
        if any(is_word(t[p]) for t in texts):
            for t in out:
                if not is_word(t[p]):
                    t[p] = None
    return out


def fitch_e(tree, texts, pos):
    if isinstance(tree, int):
        r = texts[tree][pos]
        return set() if r is None else {r}
    votes = Counter(r for t in tree for r in fitch_e(t, texts, pos))
    if not votes:
        return set()
    top = max(votes.values())
    return {r for r, v in votes.items() if v == top}


def reconstruct(texts, tree=None, editor=False):
    use = editor_filter(texts) if editor else texts
    out = []
    for p in range(len(texts[0])):
        cands = fitch_e(tree, use, p) if tree is not None else {t[p] for t in use if t[p] is not None}
        if not cands:
            cands = {t[p] for t in texts}
        c = Counter(t[p] for t in texts if t[p] in cands)
        top = max(c.values())
        out.append(TIE.choice(sorted(r for r, v in c.items() if v == top)))   # ties: a coin, not list order
    return out


TIE = random.Random(0)
