# The ant family

## What this is, plainly

**Langton's ant** is an imaginary ant on a grid of squares. Each square has a colour. Every step, the ant looks at its square, turns left or right depending on that colour, changes the square to the next colour, and steps forward. That's the whole rule.

The rule can be written as a string with one letter per colour. The classic ant is `RL`: on colour 0 turn **R**ight, on colour 1 turn **L**eft. `LLRR` means four colours: left, left, right, right. Every string of L's and R's is a different ant. Here I ran every one up to 8 letters, 235 different ants in all.

## What I found

**Three kinds of ant** (`gallery.png`, all 247 strings after 150,000 steps):
- **Highway builders** (26 distinct ones reached the grid's edge within 150,000 steps; 6 of those only after step 20,000): after a while they stop wandering and walk off in a straight line forever, like the classic ant. In the gallery they're the thin diagonal lines.
- **Chaos**: most ants make a grainy blob that keeps spreading and never settles.
- **Symmetric ones**: a few grow neat, chunky patterns that look like they were planned.

**Which ants are symmetric?** I remembered a claim that ants whose rule comes in *pairs of repeated letters* (`LL RR`, `LL LL RR`, …) grow symmetric patterns. I tested it on all 235 (`symmetry_test.py`), checking each pattern's mirror symmetry every 100 steps for 20,000 steps:
- All 20 paired rules keep returning to **perfect** symmetry as they grow.
- No unpaired rule does, once its pattern is a decent size. Small early patterns can be symmetric by accident, which fooled my first version of the test.
- The twist: "paired" includes rules that only pair up **if the string wraps around**. `LRRRRL` = `L RR RR L`, where the last `L` pairs with the first. Those were the most reliably symmetric of all.
- The symmetry comes and goes: the pattern is perfect, then lopsided while the ant draws the next layer, then perfect again.

**Bonus:** a repeated rule like `LLRRLLRR` (that's `LLRR` twice) makes exactly the same ant path as `LLRR`, only with more colours. 12 of my 247 strings were repeats like that.

**The poster** (`symmetric.png`): all 20 symmetric ants, each caught at a moment of perfect symmetry. They look like small woven rugs. Each has exactly one mirror line, never two.

## Files

| File | What |
| --- | --- |
| `ants.py` | runs every rule, writes `gallery.png` and `results.txt` |
| `symmetry_test.py` | the paired-rules test (about 3 minutes) |
| `symmetric_poster.py` | writes `symmetric.png` |
| `LLLLRRL.png` | the one rule that looked like an exception: tiny and slow-growing, symmetric by accident at step 5,100, then never again |

Everything is stdlib Python. Run from this folder: `python ants.py`.
