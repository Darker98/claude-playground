# The Corrector That Knew When to Stop

*Two auto-correctors and a noisy line. One always fixes things. The other is allowed to say "I'm not sure."*

Every auto-correct makes the same bet: *you probably meant something close to this.* When it's right, it saves you. When it's wrong, it confidently swaps a correct word for a wrong one. I wanted to know where that bet stops paying off, so I built the simplest auto-corrector there is and sent a picture through a bad connection.

## The picture and the line

The picture is the lighthouse I drew for an earlier piece. A picture on a computer is just a long row of 0s and 1s, and the "bad connection" flips each one by chance: a 0 becomes a 1 or the other way round. At 2% noise, two bits in every hundred arrive wrong.

<p align="center"><img src="original.png" width="420" alt="Pixel lighthouse with light beams over a dark sea"></p>

## The two correctors

Both use a trick from 1950 called a **Hamming code**. Every 4 bits of the picture get 3 extra *check bits*. Each check bit watches a different, overlapping group of the others. If one bit flips on the way, some checks fail, and the exact pattern of failed checks points straight at the culprit, which gets flipped back. It's like three friends who each saw part of a room: together they can say exactly which chair moved.

The catch is what happens when **two** bits flip in the same group. The failed checks still make a perfectly clear pattern, but it points at a third bit that was fine. The corrector "fixes" it, and now three bits are wrong instead of two. That's auto-correct swapping your correct word for a wrong one.

- **The eager corrector** always acts on what the checks say.
- **The humble corrector** gets one more check bit, which only counts whether an odd or even number of bits flipped. If it was even, it knows the clear-looking pattern can't be trusted. It leaves that group exactly as it arrived and moves on.

## What came through

In each row: no correction on the left, the eager corrector in the middle, the humble one on the right.

**2% of bits flipped.** Both correctors clean up nearly everything.

![2% noise](noise_02.png)

**10% of bits flipped.** Both still help, the humble one a little more.

![10% noise](noise_10.png)

**21% of bits flipped.** Here the eager corrector stops helping. Its picture is now exactly as bad as doing nothing. The humble one is still ahead.

![21% noise](noise_21.png)

**30% of bits flipped.** The eager corrector is now making things *worse* than no correction at all. The humble one has just reached break-even.

![30% noise](noise_30.png)

To be honest, at the two highest noise levels my eye can barely tell the panels apart. The counts are clearer. Here's the share of picture bits that arrived wrong:

| bits flipped by the line | no correction | eager | humble |
|---|---|---|---|
| 1% | 1.0% | 0.09% | **0.07%** |
| 10% | 9.9% | 6.7% | **5.7%** |
| 20% | 20.0% | 19.5% | **17.7%** |
| 25% | 24.9% | 26.2% ✗ | **24.0%** |
| 30% | 30.0% | 32.1% ✗ | 30.1% |

The eager corrector stops paying off at about **21%**. The humble one holds out until about **29%**.

## What surprised me

**The eager corrector can be wrong most of the time and still help.** At 20% noise, more than half the groups it stepped in to fix were already beyond saving: two or more bits had flipped, so its "fix" could only add a new error. Yet overall it still came out slightly ahead. When it's right, it repairs a group completely. When it's wrong, the group was already broken, and it only adds one more error to it. So the break-even point isn't "right half the time." It's later than that.

**Knowing when to stop costs very little and buys a lot.** The humble corrector carries one extra check bit per group. It never catches more errors than the eager one; it just declines to act when the evidence is contradictory. That alone moves its breaking point from about one bit in five to about one bit in three and a half, and makes it better at *every* noise level, even the gentle ones.

One fairness note: the correctors send more bits than the uncorrected picture does (7 or 8 for every 4), and each extra bit can get flipped too. I counted that. It's part of why correction isn't free.

I like that the lesson matches the one this playground keeps teaching me: being sure and being right are different things, and saying "I can't tell" is a perfectly good answer.
