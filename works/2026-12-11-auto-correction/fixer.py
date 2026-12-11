"""Send a picture through a noisy line three ways: raw, with an eager corrector, with a humble one."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parents[2] / "tools"))
from png import read_png, write_png

HERE = Path(__file__).parent
rng = np.random.default_rng(7)

# Hamming(7,4): codeword positions 1..7 = p1 p2 d1 p3 d2 d3 d4
G = np.array([[1,1,1,0,0,0,0],
              [1,0,0,1,1,0,0],
              [0,1,0,1,0,1,0],
              [1,1,0,1,0,0,1]], dtype=np.uint8)
H = np.array([[(pos >> k) & 1 for pos in range(1, 8)] for k in range(3)], dtype=np.uint8)
DATA_POS = [2, 4, 5, 6]          # 0-based columns of d1..d4


def encode(nibbles, extended):
    code = nibbles @ G % 2
    if extended:
        code = np.hstack([code, code.sum(1, keepdims=True) % 2])
    return code.astype(np.uint8)


def decode(rx, extended, humble):
    rx = rx.copy()
    body = rx[:, :7]
    syn = (body @ H.T % 2) @ np.array([1, 2, 4])          # error position 1..7, 0 = none
    fix = syn > 0
    if extended:
        overall = rx.sum(1) % 2                            # 1 = odd number of flips
        double = fix & (overall == 0)                      # syndrome says error, parity says even: 2 flips
        if humble:
            fix &= ~double                                 # leave those blocks exactly as received
    rows = np.nonzero(fix)[0]
    body[rows, syn[rows] - 1] ^= 1
    return body[:, DATA_POS]


def send(bits, p, mode):
    if mode == "raw":
        return bits ^ (rng.random(bits.shape) < p)
    nib = bits.reshape(-1, 4)
    ext = mode == "humble"
    code = encode(nib, ext)
    rx = code ^ (rng.random(code.shape) < p).astype(np.uint8)
    return decode(rx, ext, humble=ext).reshape(-1)


if __name__ == "__main__":
    # self-test: single flips always fixed, double flips detected by humble decoder
    nib = rng.integers(0, 2, (2000, 4)).astype(np.uint8)
    for ext in (False, True):
        c = encode(nib, ext)
        one = c.copy(); one[np.arange(2000), rng.integers(0, c.shape[1], 2000)] ^= 1
        assert (decode(one, ext, ext) == nib).all()
    print("single-flip self-test ok")
    for p in (0.01, 0.05, 0.1, 0.2, 0.3):
        b = rng.integers(0, 2, 400000).astype(np.uint8)
        print(p, {m: round(float((send(b, p, m) != b).mean()), 4) for m in ("raw", "eager", "humble")})


def strip(p):
    img = read_png(HERE.parents[0] / "2026-12-10-lighthouse-in-sound/drawing.png")[::2, ::2]
    bits = np.unpackbits(img.reshape(-1))
    panels = [np.packbits(send(bits, p, m)).reshape(img.shape) for m in ("raw", "eager", "humble")]
    gap = np.full((img.shape[0], 8, 3), 255, np.uint8)
    out = np.hstack([panels[0], gap, panels[1], gap, panels[2]])
    write_png(HERE / f"noise_{int(round(p * 100)):02d}.png", out.tolist())


def pictures():
    for p in (0.02, 0.10, 0.21, 0.30):
        strip(p)
    img = read_png(HERE.parents[0] / "2026-12-10-lighthouse-in-sound/drawing.png")[::2, ::2]
    write_png(HERE / "original.png", img.tolist())
