"""Render all 256 elementary cellular automata on one SVG poster.

Each tile starts from a single live cell and runs for H generations.
Tiles are tinted by how much of their area is alive, so the quiet rules
fade and the busy ones stand out.

    python poster.py   # writes poster.svg next to this file
"""
from pathlib import Path

W, H = 63, 32          # cells per tile: width (odd, so the seed is centred) and generations
CELL = 3               # px per cell
GAP = 14               # px between tiles (room for the label)
COLS = 16


def run(rule):
    row = [0] * W
    row[W // 2] = 1
    rows = [row]
    for _ in range(H - 1):
        row = [(rule >> (row[(i - 1) % W] << 2 | row[i] << 1 | row[(i + 1) % W])) & 1 for i in range(W)]
        rows.append(row)
    return rows


def colour(density):
    # cold blue for sparse rules, warm orange for dense ones
    t = min(1.0, density * 2)
    r, g, b = int(40 + 200 * t), int(70 + 70 * t), int(160 - 110 * t)
    return f"rgb({r},{g},{b})"


def main():
    tw, th = W * CELL, H * CELL
    pw, ph = COLS * (tw + GAP) + GAP, (256 // COLS) * (th + GAP) + GAP
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{pw}" height="{ph}" '
           f'font-family="monospace" font-size="10">',
           f'<rect width="{pw}" height="{ph}" fill="#111"/>']
    for rule in range(256):
        rows = run(rule)
        alive = sum(map(sum, rows))
        x0 = GAP + (rule % COLS) * (tw + GAP)
        y0 = GAP + (rule // COLS) * (th + GAP)
        fill = colour(alive / (W * H))
        path = "".join(f"M{x0 + x * CELL},{y0 + y * CELL}h{CELL}v{CELL}h-{CELL}z"
                       for y, r in enumerate(rows) for x, c in enumerate(r) if c)
        out.append(f'<rect x="{x0}" y="{y0}" width="{tw}" height="{th}" fill="#1b1b1b"/>')
        if path:
            out.append(f'<path d="{path}" fill="{fill}"/>')
        out.append(f'<text x="{x0}" y="{y0 - 3}" fill="#888">{rule}</text>')
    out.append("</svg>")
    Path(__file__).with_name("poster.svg").write_text("\n".join(out))


if __name__ == "__main__":
    main()
