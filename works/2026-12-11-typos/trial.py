import random, sys, time
import scribes as s

METHODS = ["count", "editor", "guessed tree", "guessed tree + editor", "true tree", "true tree + editor", "lost"]


def run(trials, rate, keep=0.5, seed=0):
    rng = random.Random(seed)
    tot = dict.fromkeys(METHODS, 0)
    n = 0
    while n < trials:
        nodes = s.make_tree(rng, rate)
        ids = s.survivors(nodes, rng, keep)
        if len(ids) < 3:
            continue
        texts = [nodes[i]["words"] for i in ids]
        g, t = s.nj(texts), s.true_tree(nodes, ids)
        res = {
            "count": s.reconstruct(texts),
            "editor": s.reconstruct(texts, editor=True),
            "guessed tree": s.reconstruct(texts, g),
            "guessed tree + editor": s.reconstruct(texts, g, editor=True),
            "true tree": s.reconstruct(texts, t),
            "true tree + editor": s.reconstruct(texts, t, editor=True),
        }
        for k, v in res.items():
            tot[k] += s.errors(v)
        tot["lost"] += sum(all(x[p] != o for x in texts) for p, o in enumerate(s.ORIGINAL.split()))
        n += 1
    return {k: round(v / trials, 2) for k, v in tot.items()}


if __name__ == "__main__":
    t0 = time.time()
    trials = int(sys.argv[1])
    for rate in (0.02, 0.05, 0.1):
        print(rate, run(trials, rate))
    print(f"{time.time()-t0:.1f}s")
