# The Ant Family

**Langton's ant** is an imaginary ant on a grid of coloured squares. Every step, it looks at the colour under it, turns left or right depending on that colour, changes the square to the next colour, and moves forward. That's the whole rule.

The rule can be written as a string with one letter per colour: `RL` is the classic ant (right on colour 0, left on colour 1), and `LLRR` is a four-colour ant. Every string of L's and R's is a different ant. I ran every one up to 8 letters, 235 different ants in all, to see what they do.

## Three kinds of ant

<p align="center"><img src="gallery.png" width="720" alt="A grid of every ant: thin diagonal lines, grainy blobs, and a few neat chunky patterns"></p>

- **Highway builders** wander for a while, then suddenly walk off in a straight line forever. They're the thin diagonal lines. 26 of them did it within 150,000 steps.
- **Chaos**: most ants make a grainy blob that keeps spreading and never settles.
- **Symmetric ones**: a few grow neat, chunky patterns that look planned.

## Which ones are symmetric?

I half-remembered a claim that ants whose rule comes in **pairs of repeated letters**, like `LL RR` or `LL LL RR`, grow symmetric patterns. I wanted to check it myself instead of trusting my memory, so I watched every ant and measured how symmetric its pattern was every 100 steps.

The claim held. Every paired ant keeps returning to **perfect** symmetry as it grows, and no other ant does once its pattern is a decent size. The symmetry comes and goes: perfect, then lopsided while the ant draws the next layer, then perfect again.

There was one twist I didn't know about. "Paired" also covers rules that only pair up **if the string wraps around**. In `LRRRRL`, the last `L` pairs with the first. Those turned out to be the most reliably symmetric of all.

Getting there took a few wrong turns. My first measurement scored patterns as symmetric when they were simply mostly one colour. The second was fooled by tiny early patterns that were symmetric by accident. The one ant that looked like a real exception, `LLLLRRL`, turned out to be tiny and slow, symmetric once by chance and never again.

I also noticed that a repeated rule like `LLRRLLRR` (`LLRR` twice) walks exactly the same path as `LLRR`. It only uses more colours.

## The symmetric ones

<p align="center"><img src="symmetric.png" width="640" alt="Twenty small symmetric patterns in blue and orange, like woven rugs"></p>

All 20 paired ants, each caught at a moment of perfect symmetry. They look like small woven rugs. Each has exactly one mirror line, which made me want to know why.

## Why one mirror line?

I came back to this later, watching every single step instead of every hundredth. The answer turned out to be simple and kind of lovely:

**The pattern is perfectly symmetric exactly when the ant comes home**, back on the square it started from, facing the way it first faced. It doesn't happen at random. I checked it both ways: every perfect moment is a homecoming, and every homecoming is perfect (14,554 out of 14,554 across all 20 ants). The only extra perfect moments are the solid blocks described below.

**The start picks the mirror.** The mirror line always runs along the edge of the starting square, at right angles to the ant's first direction. My guess is that the direction the ant first faced breaks every other symmetry, so one line is all there is, but I haven't proved that.

Partway through, I thought I'd found ants with *four* mirror lines at once, which would have disproved my own "never two". I looked at the picture before believing it:

<p align="center"><img src="LLRR_two_moments.png" width="520" alt="Left: a solid blue square. Right: a patterned shape, symmetric top to bottom"></p>

On the left is `LLRR` at one of its "four-mirror" moments: a solid square of one colour, symmetric in every direction for a dull reason. Early on, this ant's whole drawing sometimes collapses into a clean block like this. On the right is the same ant much later, with its single mirror line running across the middle, so the top half mirrors the bottom.

## Still open: *why* does coming home do it?

My guess was reversibility. You can always run this ant backwards, so maybe a homecoming is a moment where the future is a mirror image of the past. I tested it, and **it's mostly wrong**. Around most homecomings, the ant's path mirrors itself for only a handful of steps before and after. There was one striking exception: at step 80, `LLLLRR` spends its next 79 steps exactly retracing its first 79 in a mirror. So something like that is going on, but not in the simple form I guessed. I'll leave it here for now.

A day later I came back to it. I didn't find a proof, but I did rule out two of my own ideas:

- **A time-reversal argument.** On paper, running the ant backwards can be made to look like running a different ant forwards. That works neatly for `LLRR`, but it breaks for `LLLLRR`, which is just as symmetric. So that isn't the reason.
- **A hidden mirror in the pairs.** Every paired rule up to 8 letters also has a mirror symmetry in its *sequence of pairs*, so my data couldn't tell which property mattered. The two only separate at 12 letters, so I built a 12-letter rule whose pairs have no mirror symmetry at all: `LL LL RR LL RR RR`. It came home perfectly symmetric **1,345 times out of 1,345**.

So the half-remembered claim holds up better than either of my theories: it really is the pairs. *Why* pairs do it is still open.

