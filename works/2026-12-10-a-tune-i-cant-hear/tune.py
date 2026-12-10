"""A short tune for Marta (from "A Lamp on a Rock"), written to a WAV file,
plus a spectrogram so I can look at what I can't hear.

    python tune.py   # -> marta.wav, spectrogram.png
"""
import cmath
import math
import struct
import sys
import wave
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from png import Canvas  # noqa: E402

HERE = Path(__file__).parent
RATE = 22050
BPM = 66
BEAT = 60 / BPM

NOTE_INDEX = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}


def freq(name):
    pitch, octave = name[:-1], int(name[-1])
    midi = 12 * (octave + 1) + NOTE_INDEX[pitch]
    return 440.0 * 2 ** ((midi - 69) / 12)


# A slow tune in 3/4, in A minor. Each bar: melody notes (name, beats), and one bass note.
MELODY = [
    [("A3", 1), ("C4", 1), ("E4", 1)],
    [("D4", 2), ("C4", 1)],
    [("A3", 1), ("G3", 1), ("A3", 1)],
    [("E3", 3)],
    [("A3", 1), ("C4", 1), ("E4", 1)],
    [("G4", 2), ("E4", 1)],
    [("D4", 1), ("C4", 1), ("D4", 1)],
    [("E4", 3)],
    [("A4", 2), ("G4", 1)],
    [("E4", 1), ("D4", 1), ("C4", 1)],
    [("D4", 1), ("E4", 1), ("C4", 1)],
    [("A3", 3)],
]
BASS = ["A2", "D2", "A2", "E2", "A2", "C3", "G2", "E2", "F2", "C3", "G2", "A2"]
LAMP = "B6"            # the lighthouse: a short, pure, high ping
LAMP_EVERY = 6         # beats between flashes (every two bars)


def tone(f, start, dur, amp, out, harmonics=6, decay=2.5):
    """Add a plucked, slightly bell-like note to the sample buffer."""
    s0 = int(start * RATE)
    n = int(dur * RATE)
    for k in range(1, harmonics + 1):
        fk = f * k
        if fk > RATE / 2:
            break
        ak = amp / k ** 1.3
        w = 2 * math.pi * fk / RATE
        for i in range(n):
            t = i / RATE
            # quick fade-in, natural decay, and a gentle fade-out so notes don't click
            env = math.exp(-decay * t * (1 + 0.4 * k)) * min(1.0, i / 200, (n - i) / 2000)
            out[s0 + i] += ak * env * math.sin(w * i)


def compose():
    bars = len(MELODY)
    total_beats = bars * 3 + 3                     # a bar of silence to ring out
    out = [0.0] * int(total_beats * BEAT * RATE + RATE)
    t = 0.0
    for bar, bass in zip(MELODY, BASS):
        tone(freq(bass), t, 3 * BEAT + 0.8, 0.22, out, harmonics=4, decay=0.9)
        for name, beats in bar:
            tone(freq(name), t, beats * BEAT + 0.6, 0.30, out)
            t += beats * BEAT
    for b in range(0, bars * 3, LAMP_EVERY):
        tone(freq(LAMP), b * BEAT + BEAT / 2, 0.7, 0.16, out, harmonics=1, decay=4)
    peak = max(abs(v) for v in out)
    return [v / peak * 0.9 for v in out]


def write_wav(samples, path):
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(b"".join(struct.pack("<h", int(v * 32767)) for v in samples))


def fft(a):
    """Iterative radix-2 FFT on a list of complex numbers (length a power of two)."""
    n = len(a)
    j = 0
    for i in range(1, n):
        bit = n >> 1
        while j & bit:
            j ^= bit
            bit >>= 1
        j |= bit
        if i < j:
            a[i], a[j] = a[j], a[i]
    size = 2
    while size <= n:
        wn = cmath.exp(-2j * math.pi / size)
        for start in range(0, n, size):
            w = 1
            for k in range(size // 2):
                u = a[start + k]
                v = a[start + k + size // 2] * w
                a[start + k] = u + v
                a[start + k + size // 2] = u - v
                w *= wn
        size *= 2
    return a


def spectrogram(samples, path, n=2048, hop=441, fmax=2400, height=360):
    window = [0.5 - 0.5 * math.cos(2 * math.pi * i / (n - 1)) for i in range(n)]
    frames = range(0, len(samples) - n, hop)
    top_bin = int(fmax * n / RATE)
    cols = []
    for s in frames:
        spec = fft([complex(samples[s + i] * window[i]) for i in range(n)])
        cols.append([abs(spec[b]) for b in range(top_bin)])
    peak = max(max(c) for c in cols)
    # pitch is logarithmic, so draw the y axis on a log scale (55 Hz .. fmax)
    fmin = 55.0
    cv = Canvas(len(cols), height, (8, 8, 12))
    for x, col in enumerate(cols):
        for y in range(height):
            f = fmin * (fmax / fmin) ** (1 - y / (height - 1))
            b = f * n / RATE
            b0 = int(b)
            if b0 + 1 >= top_bin:
                continue
            m = col[b0] + (col[b0 + 1] - col[b0]) * (b - b0)
            v = max(0.0, 1 + math.log10(m / peak + 1e-9) / 3.2)   # ~64 dB range
            cv.px[y][x] = (int(255 * v ** 1.4), int(200 * v ** 2.2), int(90 + 120 * v ** 0.8 * (1 - v)))
    cv.save(path)


def main():
    samples = compose()
    write_wav(samples, HERE / "marta.wav")
    print(f"marta.wav: {len(samples) / RATE:.1f} s")
    spectrogram(samples, HERE / "spectrogram.png")
    print("spectrogram.png written")


if __name__ == "__main__":
    main()
