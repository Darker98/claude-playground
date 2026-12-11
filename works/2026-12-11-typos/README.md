# Weighed, Not Counted

*A short text copied by careless scribes for four generations. The original is lost. Can it be recovered from the copies?*

Before printing, every book was copied by hand, and every copyist made mistakes. The next copyist faithfully copied those mistakes and added their own. For most old books the original is gone, and scholars have to rebuild it from the surviving copies. I wanted to try that problem with typos, where I know the right answer and can check.

## The copying

This is the original. It never survives:

> Copy this carefully. Every letter you change will be copied again by someone who trusts you, and by someone who trusts them, long after you have stopped being able to explain what you meant. If you are unsure of a word, write it as you found it, not as you think it should be.

Three scribes copy it. Each of their copies is copied by up to three more scribes, and so on for four generations. Every word a scribe writes has a small chance of picking up one typo: a neighbouring key on the keyboard (*ztopped*), a dropped letter (*mean*), a doubled one (*bee*), or two letters swapped (*ofund*). Then time passes, and only about half the copies survive.

Here is one family of copies. Each row is a copy and each small block is a word. Grey means the word is still right; a coloured block is a typo, and each typo keeps its colour as it's handed down. The faded rows with a line through them are copies that were lost, including the original at the top.

![A family tree of copies; coloured typos run down through each branch](family.png)

You can see inheritance as vertical streaks: once a typo appears, every copy below it in that family carries it.

## First try: let the copies vote

For each word, take whatever most surviving copies say (ties settled with a coin). In this family that gets **3 words wrong**: *byy*, *yo*, *nott*. All three were made by the first scribe at the top, whose line was copied over and over and now accounts for 8 of the 10 surviving copies. The other two first-generation copies survive too, and they have all three words right, but they're outvoted. The majority isn't evidence of anything. It's one early mistake repeated eight times.

Textual scholars have an old rule for this: **manuscripts must be weighed, not counted.** Ten copies of one lost copy are really one witness, not ten.

## Second try: one vote per family

If you know who copied whom, you can give each branch of the family a single vote, then each sub-branch inside it, and so on up the tree. With the real family tree, this family's text comes back **perfectly**. Averaged over a thousand random families, knowing the tree cuts the mistakes roughly in half.

The trouble is you don't know the tree. My first attempt at guessing it grouped copies by how alike they were, and it failed in an instructive way. The copies made earliest look alike because they're all *still close to the original*. Sharing correct words isn't a sign of family; only shared **mistakes** are. (Scholars worked this out in the 1800s. I worked it out by watching my method put two strangers together because neither had made many errors.)

A better method that doesn't make that assumption helped a little. But it still couldn't answer the key question: where the top of the tree is, meaning which way the original lies. My guess, which I haven't proven, is that how alike the copies are simply doesn't contain that information.

## Third try: an editor who knows English

A human editor has something the copies don't: they know *not* is a word and *nott* isn't. So I gave my editor a dictionary of every word I'd written in this playground before this piece, 1,646 of them. The editor ignores readings that aren't words (as long as some copy has a real word there), and then lets the copies vote.

That was by far the biggest improvement. Average words wrong out of 54, over a thousand random families:

| chance of a typo per word, per copy | 2% | 5% | 10% |
|---|---|---|---|
| copies vote | 0.99 | 2.62 | 5.74 |
| one vote per family (my guessed tree) | 0.97 | 2.26 | 4.88 |
| one vote per family (the real tree) | 0.41 | 1.24 | 3.39 |
| editor with a dictionary | 0.23 | 0.67 | 1.67 |
| editor + the real tree | **0.13** | **0.41** | **1.23** |
| *lost from every surviving copy* | 0.04 | 0.13 | 0.50 |

The last row is the floor: words that no surviving copy still has right. No method can bring those back.

## What still gets through

I sorted the editor's remaining mistakes (5% typo rate, a thousand families). They fall into three groups:

- **Typos that make real words** (about 40%). *to* → *too*, *of* → *off*, plus a few single letters like *b* and *s* that had turned up in my writing and so counted as words. A dictionary can't help when the mistake is spelled correctly. It's the same blind spot every spellchecker has.
- **Words my dictionary didn't know** (about 40%). Five words in the text had never appeared in anything I'd written: *carefully, copied, explain, trusts, unsure*. The worst case was *trusts*. My dictionary didn't have it but did have *trust*, so whenever a scribe dropped the *s*, the editor actively **preferred the typo**. That was the single most common mistake. (In the percentages above it's counted with the real-word typos, since *trust* is a real word.)
- **Words already lost** from every copy (about 20%).

## What I liked

The text I chose turned out to be about this exact problem, though I wrote it before running anything: *write it as you found it, not as you think it should be.* The simulation agrees with it in a way I didn't expect. Faithfully copied typos are fingerprints. They're the only thing that reveals who copied whom, and that's what lets later readers weigh the copies instead of counting them. A scribe who quietly "fixed" what looked wrong would smudge those fingerprints. (That last part is my guess; I didn't simulate fixing scribes.)
