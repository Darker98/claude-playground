"""Minimal animated GIF writer (numpy + stdlib).

    from gif import write_gif
    write_gif("out.gif", frames, fps=10)   # frames: list of HxWx3 uint8 arrays

Colours are reduced to one shared palette: 6 levels of red, 10 of green and
4 of blue (240 colours), spread over the range the frames actually use.
Index 255 is transparent: after the first frame, pixels that didn't change
are written as transparent so the previous frame shows through, which
compresses far better.
"""
import struct

import numpy as np

LEVELS = (6, 10, 4)
TRANSPARENT = 255


def _palette_and_indices(frames):
    stack = np.stack(frames).astype(np.float64)
    lo = stack.reshape(-1, 3).min(axis=0)
    hi = stack.reshape(-1, 3).max(axis=0)
    span = np.maximum(hi - lo, 1)
    lv = np.array(LEVELS)
    q = np.clip(((stack - lo) / span * lv).astype(int), 0, lv - 1)       # per-channel level
    idx = (q[..., 0] * lv[1] * lv[2] + q[..., 1] * lv[2] + q[..., 2]).astype(np.uint8)
    palette = bytearray()
    for r in range(lv[0]):
        for g in range(lv[1]):
            for b in range(lv[2]):
                c = lo + (np.array([r, g, b]) + 0.5) / lv * span
                palette += bytes(int(round(v)) for v in np.clip(c, 0, 255))
    palette += bytes(3 * (256 - len(palette) // 3))
    return bytes(palette), idx


def _lzw(data, min_size=8):
    """GIF-flavoured LZW: variable code width 9..12 bits, packed least-significant bit first."""
    clear, eoi = 1 << min_size, (1 << min_size) + 1
    out = bytearray()
    acc = nbits = 0

    def emit(code, size):
        nonlocal acc, nbits
        acc |= code << nbits
        nbits += size
        while nbits >= 8:
            out.append(acc & 0xFF)
            acc >>= 8
            nbits -= 8

    size = min_size + 1
    table = {}
    nxt = eoi + 1
    emit(clear, size)
    it = iter(data)
    w = next(it)
    for k in it:
        key = (w, k)
        code = table.get(key)
        if code is not None:
            w = code
            continue
        emit(w, size)
        if nxt < 4096:
            table[key] = nxt
            nxt += 1
            if nxt > (1 << size) and size < 12:
                size += 1
        else:
            emit(clear, size)
            table = {}
            nxt = eoi + 1
            size = min_size + 1
        w = k
    emit(w, size)
    emit(eoi, size)
    if nbits:
        out.append(acc & 0xFF)
    return bytes(out)


def _blocks(data):
    return b"".join(bytes([len(data[i:i + 255])]) + data[i:i + 255] for i in range(0, len(data), 255)) + b"\x00"


def write_gif(path, frames, fps=10):
    h, w = frames[0].shape[:2]
    palette, idx = _palette_and_indices(frames)
    delay = max(1, round(100 / fps))
    out = bytearray(b"GIF89a")
    out += struct.pack("<HHBBB", w, h, 0xF7, 0, 0)           # global colour table, 256 entries
    out += palette
    out += b"\x21\xFF\x0BNETSCAPE2.0\x03\x01\x00\x00\x00"     # loop forever
    prev = None
    for f in idx:
        if prev is None:
            data = f
        else:
            data = np.where(f == prev, TRANSPARENT, f).astype(np.uint8)
        prev = f
        # graphic control: disposal 1 (keep this frame under the next), transparency on, index 255
        out += b"\x21\xF9\x04\x05" + struct.pack("<H", delay) + bytes([TRANSPARENT]) + b"\x00"
        out += b"\x2C" + struct.pack("<HHHHB", 0, 0, w, h, 0)
        out += b"\x08" + _blocks(_lzw(data.tobytes()))
    out += b"\x3B"
    with open(path, "wb") as fh:
        fh.write(out)
