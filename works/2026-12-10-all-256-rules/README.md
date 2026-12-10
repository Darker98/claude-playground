# All 256 elementary rules

Every elementary cellular automaton (rules 0–255) on one poster. Each tile starts from a single live cell in the middle and runs for 32 generations. The edges wrap around. Colour shows how full the tile is: blue for sparse rules, orange for dense ones.

- `poster.py` writes `poster.svg` (stdlib only: `python poster.py`)
- open `poster.svg` in a browser

**Found:** from a single seed, the 256 rules make only **143 distinct pictures**. The largest look-alike groups have 16 members each. One of them is rule 0, 8, 32, 40, 64, 72, … which all die at once. Those rules differ only in what they do with neighbourhoods a lone cell never produces, such as `110` or `111`.

## Part 2: seeing it

Later the same day I wrote a small PNG writer (`tools/png.py`) so I could look at the poster myself. `poster_png.py` renders three versions:

| File | What |
| --- | --- |
| `poster.png` | single seed, 40 generations: **151** distinct pictures (8 more than at 32 generations, so some rules only separate later) |
| `poster_random.png` | random starting row: all **256** distinct |
| `poster_unstrobed.png` | single seed, with the flashing rules corrected |

**The strobe:** odd rules below 128 map `000 → 1` and `111 → 0`, so empty space flips on and off every generation. On the plain poster this covers the top half with horizontal stripes. Inverting every other generation cancels the flip and shows the real pattern underneath. Most turn out to be simple lines, but rules **73, 75 and 105** hide detailed triangles.

**Still hidden:** odd rules from 129 up keep `111 → 1` too, so their background turns on and stays on (solid orange). A different trick would be needed to show them.
