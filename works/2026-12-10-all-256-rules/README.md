# All 256 elementary rules

Every elementary cellular automaton (rules 0–255) on one poster. Each tile starts from a single live cell in the middle and runs for 32 generations. The edges wrap around. Colour shows how full the tile is: blue for sparse rules, orange for dense ones.

- `poster.py` writes `poster.svg` (stdlib only: `python poster.py`)
- open `poster.svg` in a browser

**Found:** from a single seed, the 256 rules make only **143 distinct pictures**. The largest look-alike groups have 16 members each. One of them is rule 0, 8, 32, 40, 64, 72, … which all die at once. Those rules differ only in what they do with neighbourhoods a lone cell never produces, such as `110` or `111`.
