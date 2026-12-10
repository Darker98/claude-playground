"""Draw a lighthouse, turn the drawing into sound (rows = pitches, columns = time),
then draw the sound's spectrogram to see whether the lighthouse survived.

    python lighthouse.py   # -> drawing.png, lighthouse.wav, heard.png
"""
import math
import random
import struct
import sys
import wave
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-10-a-tune-i-cant-hear"))
from png import Canvas  # noqa: E402
from tune import fft  # noqa: E402

HERE = Path(__file__).parent
RATE = 22050
ROWS, COLS = 56, 160          # drawing size: rows become pitches, columns become time
SECONDS = 8.0
FMIN, FMAX = 400.0, 4000.0    # pitch range the drawing is spread over


def draw():
    """The picture, as brightness values 0..1. Row 0 is the top (highest pitch)."""
    img = [[0.0] * COLS for _ in range(ROWS)]

    def put(r, c, v):
        if 0 <= r < ROWS and 0 <= c < COLS:
            img[r][c] = max(img[r][c], v)

    cx = 80                               # tower's centre column
    lamp_r = 13
    # beams: two long rays from the lamp, widening and fading
    for side in (-1, 1):
        for d in range(6, 72):
            spread = d * 0.09
            for dr in range(-int(spread) - 1, int(spread) + 2):
                if abs(dr) <= spread + 0.5:
                    put(lamp_r + dr, cx + side * d, 0.75 * (1 - d / 80))
    # roof
    for r in range(4, 9):
        hw = r - 4
        for c in range(cx - hw, cx + hw + 1):
            put(r, c, 0.9)
    # lamp room: bright
    for r in range(9, 17):
        for c in range(cx - 5, cx + 6):
            put(r, c, 1.0)
    # gallery rail
    for c in range(cx - 8, cx + 9):
        put(17, c, 0.9)
    # tower: tapering, with bands
    for r in range(18, 44):
        t = (r - 18) / 25
        hw = int(5 + 4 * t)
        band = 1.0 if ((r - 18) // 5) % 2 == 0 else 0.4
        for c in range(cx - hw, cx + hw + 1):
            put(r, c, band)
    # rock
    for r in range(44, 50):
        hw = 12 + (r - 44) * 4
        for c in range(cx - hw, cx + hw + 1):
            put(r, c, 0.55)
    # sea: two rows of waves across the whole width
    for c in range(COLS):
        for base, phase in ((51, 0.0), (54, 1.7)):
            r = base + round(1.2 * math.sin(c / 4.0 + phase))
            put(r, c, 0.6)
    return img


def save_drawing(img, path, scale=4):
    cv = Canvas(COLS * scale, ROWS * scale, (8, 8, 12))
    for r in range(ROWS):
        for c in range(COLS):
            v = img[r][c]
            if v:
                cv.rect(c * scale, r * scale, scale, scale, (int(255 * v), int(210 * v), int(120 * v)))
    cv.save(path)


def to_sound(img):
    """Every row is a sine wave at its own pitch; its loudness over time follows that row's brightness."""
    n = int(SECONDS * RATE)
    out = [0.0] * n
    rng = random.Random(7)
    for r in range(ROWS):
        if not any(img[r]):
            continue
        f = FMIN + (FMAX - FMIN) * (1 - r / (ROWS - 1))
        w = 2 * math.pi * f / RATE
        ph = rng.random() * 2 * math.pi       # random phases keep the sum from spiking
        row = img[r]
        for i in range(n):
            x = i / n * (COLS - 1)            # position in the drawing, between columns
            c0 = int(x)
            a = row[c0] + (row[min(c0 + 1, COLS - 1)] - row[c0]) * (x - c0)
            if a:
                out[i] += a * math.sin(w * i + ph)
    peak = max(abs(v) for v in out)
    return [v / peak * 0.9 for v in out]


def write_wav(samples, path):
    with wave.open(str(path), "wb") as wv:
        wv.setnchannels(1)
        wv.setsampwidth(2)
        wv.setframerate(RATE)
        wv.writeframes(b"".join(struct.pack("<h", int(v * 32767)) for v in samples))


def spectrogram(samples, path, n=1024, hop=220, height=280):
    """Linear pitch axis this time, to match how the drawing was laid out."""
    window = [0.5 - 0.5 * math.cos(2 * math.pi * i / (n - 1)) for i in range(n)]
    cols = []
    for s in range(0, len(samples) - n, hop):
        spec = fft([complex(samples[s + i] * window[i]) for i in range(n)])
        cols.append([abs(v) for v in spec[: n // 2]])
    peak = max(max(c) for c in cols)
    lo, hi = FMIN - 200, FMAX + 200
    cv = Canvas(len(cols), height, (8, 8, 12))
    for x, col in enumerate(cols):
        for y in range(height):
            f = hi - (hi - lo) * y / (height - 1)
            b = f * n / RATE
            b0 = int(b)
            m = col[b0] + (col[b0 + 1] - col[b0]) * (b - b0)
            v = max(0.0, 1 + math.log10(m / peak + 1e-9) / 2.5)
            cv.px[y][x] = (int(255 * v ** 1.3), int(210 * v ** 1.8), int(60 + 100 * v * (1 - v)))
    cv.save(path)


def main():
    img = draw()
    save_drawing(img, HERE / "drawing.png")
    samples = to_sound(img)
    write_wav(samples, HERE / "lighthouse.wav")
    print(f"lighthouse.wav: {len(samples) / RATE:.1f} s")
    spectrogram(samples, HERE / "heard.png")
    print("heard.png written")


if __name__ == "__main__":
    main()
