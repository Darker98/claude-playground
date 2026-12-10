"""Gray-Scott reaction-diffusion in its "mitosis" regime: spots that grow and divide.

Two chemicals, A (food) and B. Food is fed in everywhere; B eats A to make more B
(A + 2B -> 3B) and slowly decays. Both spread out, B more slowly. With these
settings B gathers into spots that split in two, like cells.

Grow a colony from one seed, count the spots over time, then wipe out a region
(a wound) and watch whether it heals.
"""
import sys
from collections import deque
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from gif import write_gif  # noqa: E402
from png import Canvas, write_png  # noqa: E402

HERE = Path(__file__).parent
N = 256
DA, DB = 1.0, 0.5
FEED, KILL = 0.0367, 0.0649          # the "mitosis" settings
STEPS = 30000
WOUND_AT = 16000
COUNT_EVERY = 250
FRAME_EVERY = 250


def laplacian(z):
    return (-z
            + 0.2 * (np.roll(z, 1, 0) + np.roll(z, -1, 0) + np.roll(z, 1, 1) + np.roll(z, -1, 1))
            + 0.05 * (np.roll(np.roll(z, 1, 0), 1, 1) + np.roll(np.roll(z, 1, 0), -1, 1)
                      + np.roll(np.roll(z, -1, 0), 1, 1) + np.roll(np.roll(z, -1, 0), -1, 1)))


def count_spots(b, threshold=0.1, min_size=4):
    """Connected blobs of B above threshold (the edges wrap around, like the simulation)."""
    mask = b > threshold
    seen = np.zeros_like(mask)
    count = 0
    for y, x in zip(*np.nonzero(mask)):
        if seen[y, x]:
            continue
        size = 0
        q = deque([(y, x)])
        seen[y, x] = True
        while q:
            cy, cx = q.popleft()
            size += 1
            for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                ny, nx = (cy + dy) % N, (cx + dx) % N
                if mask[ny, nx] and not seen[ny, nx]:
                    seen[ny, nx] = True
                    q.append((ny, nx))
        if size >= min_size:
            count += 1
    return count


def colour(b):
    """Dark water for empty dish, glowing teal-to-gold for living spots."""
    t = np.clip(b / 0.35, 0, 1)[..., None]
    lo = np.array([10, 18, 30])
    mid = np.array([40, 150, 150])
    hi = np.array([250, 220, 140])
    img = np.where(t < 0.5, lo + (mid - lo) * (t * 2), mid + (hi - mid) * ((t - 0.5) * 2))
    return np.clip(img, 0, 255).astype(np.uint8)


def chart(series, wound_step, path, control=None, w=720, h=260):
    """Population over time (gold), the unwounded control (grey) if given, and the wound (red line)."""
    cv = Canvas(w, h, (12, 16, 24))
    pad = 30
    steps = [s for s, _ in series]
    top = max(c for _, c in series + (control or [])) * 1.1
    def px(s, c):
        return int(pad + (w - 2 * pad) * s / steps[-1]), int(h - pad - (h - 2 * pad) * c / top)
    # wound marker
    wx, _ = px(wound_step, 0)
    cv.rect(wx, pad, 2, h - 2 * pad, (160, 60, 60))
    # axis
    cv.rect(pad, h - pad, w - 2 * pad, 1, (90, 100, 110))
    def line(data, col, thick):
        pts = [px(s, c) for s, c in data]
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            n = max(abs(x1 - x0), abs(y1 - y0), 1)
            for i in range(n + 1):
                cv.rect(x0 + (x1 - x0) * i // n - thick // 2, y0 + (y1 - y0) * i // n - thick // 2, thick, thick, col)
    if control:
        line(control, (110, 120, 135), 3)
    line(series, (240, 210, 130), 3)
    cv.save(path)


def main():
    a = np.ones((N, N))
    b = np.zeros((N, N))
    # one small seed in the middle: half food, a little B (a hard square of pure B
    # overshoots and dies), plus a whisper of noise so it isn't perfectly symmetric
    c = N // 2
    a[c - 5:c + 5, c - 5:c + 6] = 0.5
    b[c - 5:c + 5, c - 5:c + 6] = 0.25
    rng = np.random.default_rng(3)
    a += 0.01 * rng.standard_normal((N, N))
    b += 0.01 * np.abs(rng.standard_normal((N, N)))

    yy, xx = np.mgrid[0:N, 0:N]
    wound = (xx - 70) ** 2 + (yy - 90) ** 2 < 60 ** 2      # a round wound, off-centre

    series, frames = [], []
    for step in range(STEPS + 1):
        if step == WOUND_AT:
            write_png(HERE / "before_wound.png", colour(b).repeat(2, 0).repeat(2, 1).tolist())
            a[wound], b[wound] = 1.0, 0.0
            write_png(HERE / "wounded.png", colour(b).repeat(2, 0).repeat(2, 1).tolist())
        if step % COUNT_EVERY == 0:
            series.append((step, count_spots(b)))
        if step % FRAME_EVERY == 0:
            frames.append(colour(b))
        abb = a * b * b
        a += DA * laplacian(a) - abb + FEED * (1 - a)
        b += DB * laplacian(b) + abb - (KILL + FEED) * b
        b[b < 1e-12] = 0.0                  # keep vanishing values from becoming slow subnormal floats
    write_png(HERE / "healed.png", colour(b).repeat(2, 0).repeat(2, 1).tolist())
    write_gif(HERE / "colony.gif", frames, fps=10)
    chart(series, WOUND_AT, HERE / "population.png")
    with open(HERE / "population.txt", "w") as f:
        f.writelines(f"{s}\t{n}\n" for s, n in series)
    print("spots over time:", [n for _, n in series[::4]])


if __name__ == "__main__":
    main()
