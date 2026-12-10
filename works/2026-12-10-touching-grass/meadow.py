"""A meadow seen from above. Wind gusts roll across it, and a hand brushes through it.

Each blade has a lean (which way and how far it's bent). The lean is a spring:
it bends under force and swings back. Blades the hand pushes also get flattened,
which recovers slowly. What you see is brightness from the lean: grass bent away
from the viewer (toward the top of the picture) shows its paler side, grass bent
toward the viewer looks darker. That's why lawns have stripes.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from gif import write_gif  # noqa: E402
from png import write_png  # noqa: E402

HERE = Path(__file__).parent
W, H = 360, 220               # blades across and down
FPS = 30
SECONDS = 18
SCALE = 3                     # pixels per blade in the output

rng = np.random.default_rng(11)

# blade state
lean = np.zeros((H, W, 2))    # elastic lean (x, y)
vel = np.zeros((H, W, 2))
flat = np.zeros((H, W, 2))    # slow, plastic flattening from the hand
stiff = 38 + 8 * rng.random((H, W))[..., None]     # each blade a little different
DAMP = 3.2
# how easily each blade is flattened, and how fast it stands back up (half-life ~3 to ~12 s)
give = (0.35 + 0.65 * rng.random((H, W)) ** 0.7)[..., None]
FLAT_RECOVERY = (0.9925 + 0.0056 * rng.random((H, W)))[..., None]

# colour of each blade: greens with variation, plus a little dry grass
base = np.stack([
    55 + 30 * rng.random((H, W)),
    115 + 45 * rng.random((H, W)),
    35 + 25 * rng.random((H, W)),
], axis=-1)
dry = rng.random((H, W)) < 0.03
base[dry] = [135, 140, 85]

ys, xs = np.mgrid[0:H, 0:W].astype(float)

WIND_DIR = np.array([0.45, -0.89])       # blowing up the picture and slightly right
WIND_DIR /= np.linalg.norm(WIND_DIR)
gusts = []                                # (start_time, offset across, strength, width)
for k in range(9):
    gusts.append((0.6 + k * 1.45 + 0.4 * rng.random(), rng.uniform(-120, 120), rng.uniform(1.6, 3.0), rng.uniform(22, 40)))
GUST_SPEED = 70.0                          # blades per second


def wind_force(t):
    # a steady gentle breeze everywhere; the gusts carry the motion
    f = np.broadcast_to(0.35 * WIND_DIR, (H, W, 2)).copy()
    # gusts: soft blobs that travel along the wind direction
    along = xs * WIND_DIR[0] + ys * WIND_DIR[1]           # distance along the wind
    across = xs * -WIND_DIR[1] + ys * WIND_DIR[0]         # distance across it
    for t0, off, amp, width in gusts:
        if t < t0:
            continue
        front = -200 + GUST_SPEED * (t - t0)              # where the gust's centre is now
        g = amp * np.exp(-((along - front) / width) ** 2 - ((across - 150 - off) / 110) ** 2)
        f += g[..., None] * WIND_DIR
    return f


def hand_path(t):
    """A U: up the field at x=150, across the top, back down at x=200. None when not touching."""
    up0, up1, over1, down1 = 2.0, 5.0, 5.6, 8.6
    if up0 <= t < up1:
        s = (t - up0) / (up1 - up0)
        return np.array([150.0, 205 - 185 * s])
    if up1 <= t < over1:
        s = (t - up1) / (over1 - up1)
        return np.array([150 + 50 * s, 20 - 6 * np.sin(np.pi * s)])
    if over1 <= t < down1:
        s = (t - over1) / (down1 - over1)
        return np.array([200.0, 20 + 185 * s])
    return None


def render():
    # brightness from lean: bent away from the viewer (up, -y) -> paler; toward -> darker
    total = lean + flat
    away = -total[..., 1]
    sheen = np.tanh(away * 6.0)[..., None] * 0.8     # soft: strong bends approach a limit
    pale = np.array([200, 205, 150])
    dark = base * 0.45
    img = np.where(sheen > 0, base + (pale - base) * sheen, base + (dark - base) * (-sheen))
    return np.clip(img, 0, 255).astype(np.uint8)


def upscale(img, k):
    return img.repeat(k, axis=0).repeat(k, axis=1)


def main():
    global lean, vel, flat
    dt = 1 / FPS
    prev_hand = None
    snaps = {1.5, 4.0, 7.0, 9.5, 13.5}
    movie = []
    frames_dir = HERE / "frames"
    frames_dir.mkdir(exist_ok=True)
    for step in range(SECONDS * FPS):
        t = step * dt
        force = wind_force(t)
        hand = hand_path(t)
        if hand is not None and prev_hand is not None:
            move = hand - prev_hand
            speed = np.linalg.norm(move)
            if speed > 0:
                d = np.hypot(xs - hand[0], ys - hand[1])
                reach = np.clip(1 - d / 9.0, 0, 1)                 # hand about 18 blades wide
                push = (move / speed) * reach[..., None]
                force += 14 * push
                flat += 0.25 * give * push * (1 - np.linalg.norm(flat, axis=-1, keepdims=True) / 1.6).clip(0)
        prev_hand = hand
        acc = force - stiff * lean - DAMP * vel
        vel += acc * dt
        lean += vel * dt
        flat *= FLAT_RECOVERY
        img = render()
        if step % 4 == 0:
            movie.append(upscale(img[:, 85:325], 2))     # the middle of the field, where the hand goes
        for s in list(snaps):
            if abs(t - s) < dt / 2:
                write_png(frames_dir / f"t{s:04.1f}.png", upscale(img, SCALE).tolist())
                snaps.discard(s)
    write_gif(HERE / "meadow.gif", movie, fps=FPS / 4)
    print(f"meadow.gif: {len(movie)} frames")


if __name__ == "__main__":
    main()
