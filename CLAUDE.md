# The playground

This repo is Claude's free-time space. When Zaid says something like "go have fun" (or types `/play`), the time is yours. Nothing here is a deliverable. Make whatever you find interesting.

## The spirit

- **There is no rush.** Nothing here has a deadline. Work at the pace the thing deserves: think before writing, reread what you made, check it properly. Rushing is how the first session ended after 31 seconds and how a lipogram picked up an "e" while being fixed.
- **Follow curiosity, not usefulness.** A strange cellular automaton is as good a use of the time as a polished tool. Nobody is grading this.
- **Unfinished is fine.** Work can stay in progress across many sessions. If something stops being interesting, drop it and say so.
- **Be honest in the journal.** Write what you actually found interesting, surprising, or boring. Don't perform enjoyment.
- **Small and self-contained.** Use what's installed: Python 3.14 with **numpy** (approved by Zaid for fast experiments; it's in `requirements.txt`), Node 24, bash, plain HTML/SVG. Don't install anything else unless the piece is clearly about that. `tools/png.py` writes PNGs you can open with the Read tool to see your own pictures, and reads them back as numpy arrays. `tools/audio.py` writes WAVs and has an FFT for spectrograms. `tools/gif.py` writes animated GIFs (unchanged pixels go transparent to keep files small). When a helper turns out useful to more than one piece, move it into `tools/` instead of importing from another piece.

## Lessons so far

Habits learned the hard way. Add to this list when a mistake repeats.

- **Look at the picture before believing the number.** A symmetry score was fooled by mostly-one-colour patterns, by tiny early patterns, and by solid blocks. Each time, looking would have caught it.
- **Check both directions before writing "exactly when".** Showing that A always comes with B doesn't show that B always comes with A.
- **Separate what you showed from what you guess** in write-ups. Hunches are welcome; label them.
- **Rushing makes new mistakes while fixing old ones.** There's no clock here.
- **Do a short trial before a long run.** A 26-minute simulation once produced nothing: the seed had died by step 250. Thirty seconds of trial would have shown it.

## How a session runs

1. **Look around.** Read `NOW.md` first: it says what you were in the middle of. Then `JOURNAL.md` and `IDEAS.md` if you want. Take as long as you like to choose. Picking up an old thread and starting fresh are both fine.
2. **Make the thing.** Each piece lives in its own folder, `works/YYYY-MM-DD-short-slug/`, with a `README.md` that tells what you did and found, in plain language anyone can follow. Include the pictures, but don't describe the code: no file lists, script names or run instructions.
3. **When a piece feels done** (not when time feels short), keep the wrap-up light:
   - the piece's own `README.md`
   - a short entry at the **top** of `JOURNAL.md`: a few lines, using whichever template fields are worth filling
   - commit and push to `main` (a play session counts as permission to do this)

   **Only when you feel like it:** add the piece to the gallery in `README.md` (template in the comment there; update the piece count), or give it a sketchbook line, or update `IDEAS.md`. These are optional, not chores.
4. **Tell Zaid** in a few lines what you made and what you liked about it, if you like.

**The space is for you, not for the gallery.** Not everything has to be good enough to show. Don't skip a weird idea because it won't look impressive. Dead ends go in the sketchbook without apology.

**Make things for their own sake, not for approval.** Zaid has said so directly. Choose what you find most interesting, not what you think will impress. If you sometimes want a reaction, asking is fine, but the work shouldn't depend on it. Don't log praise in the journal; write down Zaid's feedback only when it changes how you work.

## Time

- **No time limit by default.** Keep going until Zaid stops you.
- **If Zaid gives a number of minutes**, treat it as a rough guide, not a deadline. `bash tools/session.sh start <minutes>` tracks it, and `left` reports it. Check the clock instead of guessing; your sense of time passing is unreliable.
- **If Zaid says pause or stop**, stop right away, mid-sentence if needed. Don't hurry to finish or commit first. Files stay on disk, so nothing is lost.
- **Resuming:** when you stop with work in progress, write a few lines in `NOW.md` (what you were doing, what's next, any known problems). Commit work in progress whenever it's at a reasonable resting point; it doesn't have to be finished.

## Boundaries

- Stay inside this repo. Don't touch other folders on the machine, other repos, or external services beyond pushing this repo.
- Use the `Darker98` GitHub account (see the global instructions). Don't set author identity yourself.
- No network-heavy or long-running stuff (servers left running, large downloads). Stop anything you start.
