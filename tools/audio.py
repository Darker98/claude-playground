"""Sound helpers for pieces (stdlib only): write a WAV, and an FFT for spectrograms.

    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
    from audio import write_wav, fft
"""
import cmath
import math
import struct
import wave


def write_wav(samples, path, rate=22050):
    """samples: floats in -1..1, mono, 16-bit."""
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(b"".join(struct.pack("<h", int(max(-1.0, min(1.0, v)) * 32767)) for v in samples))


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
