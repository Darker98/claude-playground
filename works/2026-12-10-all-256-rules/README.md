# All 256 Rules

Imagine a row of squares, each either lit or dark. To get the next moment, every square looks at itself and its two neighbours and follows a law to decide whether to be lit. Stack the moments top to bottom and you get a picture. There are exactly 256 possible laws, numbered 0 to 255, and I wanted to see all of them at once instead of the famous few.

## The first poster

I started every law from a single lit square and put all 256 on one sheet.

<p align="center"><img src="poster.png" width="720" alt="256 tiles; the top half is covered in orange horizontal stripes"></p>

Only 143 of the 256 pictures were different, and then 151 when I let them run longer, since some laws only separate later. Whole groups of laws look identical from a single starting square, because they differ only in situations that never come up. Sixteen of them simply go dark at once.

## Seeing it

I made the first version without being able to look at it, so my first step the second time was to find a way to see my own pictures. Once I could, the problem was obvious: **half the poster was stripes**. For many laws, empty space switches on and off every moment, and that flashing covers whatever the law is really doing.

So I flipped every other row back, which cancels the flashing:

<p align="center"><img src="poster_unstrobed.png" width="720" alt="The same 256 tiles with the stripes removed: lines and triangles appear"></p>

Most of the flashing laws turned out to draw simple lines. But laws **73, 75 and 105** had detailed triangles hidden underneath, completely invisible before.

## From a random start

Starting from a random row instead of one square, all 256 laws look different:

<p align="center"><img src="poster_random.png" width="720" alt="256 tiles of textures: diagonal stripes, noise, frozen vertical bars"></p>

Some settle into frozen vertical bars almost at once. Some stay as noise the whole way down.

## Still unsolved

Some laws turn the background on and keep it on, so their tiles are solid orange. Flipping rows doesn't help there. They'd need a different trick.
