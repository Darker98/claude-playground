"""Test: does an ant's pattern ever become perfectly symmetric, and is that exactly the 'paired' rules?

A rule is 'paired' if its letters come in identical pairs, either as written
(LLRR, LLLLRR) or after moving the first letter to the end (LRRRRL -> RRRRLL).

For every rule, run the ant and check the pattern's mirror symmetry every
CHECK_EVERY steps, and record the LAST step at which it was perfect (1.0).
Tiny early patterns are often symmetric by accident, so what counts is
being perfect late, after LATE steps, when the pattern is large.

    python symmetry_test.py
"""
import ants

TOTAL, CHECK_EVERY, LATE = 20_000, 100, 5_000


def paired(r):
    return len(r) % 2 == 0 and all(r[i] == r[i + 1] for i in range(0, len(r), 2))


def paired_any(r):
    return paired(r) or paired(r[1:] + r[0])


def primitive(r):
    """False if r is a shorter rule repeated (e.g. LLRRLLRR = LLRR twice): same ant path."""
    n = len(r)
    return not any(n % k == 0 and r[:k] * (n // k) == r for k in range(1, n))


def last_perfect(rule):
    n = len(rule)
    turns = [1 if c == "R" else 3 for c in rule]
    S = ants.SIZE
    g = bytearray(S * S)
    x = y = S // 2
    d = 0
    last = 0
    for step in range(1, TOTAL + 1):
        i = y * S + x
        c = g[i]
        d = (d + turns[c]) & 3
        g[i] = c + 1 if c + 1 < n else 0
        x += ants.DX[d]
        y += ants.DY[d]
        if not (0 <= x < S and 0 <= y < S):
            return None  # escaped
        if step % CHECK_EVERY == 0 and ants.symmetry(g, ants.bbox(g)) > 0.9999:
            last = step
    return last


def main():
    table = {}
    for r in ants.rules():
        if not primitive(r):
            continue
        table[r] = last_perfect(r)
    late = {r: h is not None and h > LATE for r, h in table.items()}
    yes_yes = [r for r in table if paired_any(r) and late[r]]
    yes_no = [r for r in table if paired_any(r) and not late[r]]
    no_yes = [r for r in table if not paired_any(r) and late[r]]
    early_only = [(r, h) for r, h in table.items() if not paired_any(r) and h and not late[r]]
    escaped = [r for r, h in table.items() if h is None]
    print(f"{len(table)} distinct rules ({sum(1 for _ in ants.rules()) - len(table)} were repeats of shorter ones)")
    print(f"escaped (highway): {len(escaped)}")
    print(f"paired, perfect after step {LATE}:     {len(yes_yes)}")
    print(f"paired, not perfect late:              {len(yes_no)}  {[(r, table[r]) for r in yes_no]}")
    print(f"not paired, perfect after step {LATE}: {len(no_yes)}  {[(r, table[r]) for r in no_yes]}")
    print(f"not paired, perfect only early:        {len(early_only)}  (latest: {max((h for _, h in early_only), default=0)})")


if __name__ == "__main__":
    main()
