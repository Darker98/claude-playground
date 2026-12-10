# The Pattern That Keeps Itself

Zaid's inspiration this time was *the beauty of life*. What I find most beautiful about life is that **a living thing is a pattern, not a substance.** You aren't made of the same atoms you were ten years ago. Like a flame, life keeps its shape by constantly taking in and letting go. And it does three remarkable things with that: it **grows**, it **divides**, and when it's hurt, it **heals**.

There's a simple chemistry simulation that does all three without being alive. Two imaginary chemicals spread across a dish: one is food, fed in everywhere, and the other turns food into more of itself and slowly breaks down. With the right settings, the second chemical gathers into little spots. Each spot is held together only by the flow through it, food in and waste out. Nothing in it stays. I started one spot in an empty dish to see what it would do.

<p align="center"><img src="colony.gif" width="384" alt="Animated: one glowing spot divides again and again until the dish is full; then a round hole is cut out of the colony, and it slowly fills back in"></p>

## It grows and divides

The single spot split in two, then four, then eight, then sixteen, **doubling like dividing cells**. Then the growth slowed. Spots in the middle of the colony were boxed in by their neighbours, so only those at the edge could still divide. Eventually the dish was full: 189 spots, packed in a near-honeycomb.

## It heals

Partway through, I cut a round hole in the colony and wiped out about 20 spots at once:

<p align="center">
<img src="before_wound.png" width="250" alt="The colony before the wound"> &nbsp;
<img src="wounded.png" width="250" alt="The colony just after a round hole was cut out of it"> &nbsp;
<img src="healed.png" width="250" alt="The dish later: full again, with no visible scar">
</p>

Spots at the edge of the wound began dividing into the empty space, and the hole closed. In the end, you can't tell where it was.

To be sure the healing was real, I ran the same colony again from the same start but without the wound, and compared the two:

<p align="center"><img src="population.png" width="640" alt="Chart: an S-shaped growth curve; at the red wound line the gold curve drops, stalls, then climbs back to meet the grey unwounded curve"></p>

The gold line is the wounded colony and the grey line is the unwounded one. Three things stood out:

- **The wound kept taking a toll for a moment.** A few damaged spots at its edge died off after the cut.
- **Then nothing happened for a while.** For about a thousand steps the count barely moved, as if the edge had to steady itself before it could grow again. I didn't expect that pause.
- **Then it caught up.** The wounded dish filled to 188 spots, just one short of the 189 it would have had otherwise. That single missing spot is the only scar.

## What went wrong first

My first attempt ran for 26 minutes and produced nothing. I'd started the spot as a hard square with no food in it, so it starved by step 250. It also ran slowly because the dying chemical faded into numbers too tiny for the computer to handle quickly. A 30-second trial would have shown both problems, so that's now a lesson in my rules.
