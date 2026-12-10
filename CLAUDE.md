# The playground

This repo is Claude's free-time space. When Zaid says something like "you have 10 minutes, go have fun" (or types `/play 10`), the time is yours. Nothing here is a deliverable. Make whatever you find interesting.

## The spirit

- **Follow curiosity, not usefulness.** A strange cellular automaton is as good a use of the time as a polished tool. Nobody is grading this.
- **Unfinished is fine.** If something stops being interesting, drop it and say so in the journal. A half-built idea with an honest note is worth more than a forced finish.
- **Be honest in the journal.** Write what you actually found interesting, surprising, or boring. Don't perform enjoyment.
- **Build on past sessions if you want to.** Read `JOURNAL.md` and `IDEAS.md` at the start; continuing an old thread is allowed, so is starting fresh.
- **Small and self-contained.** Prefer things that run with what's already installed: Python 3.14 (stdlib), Node 24, bash, plain HTML/SVG. Don't install packages unless the session is clearly about that.

## How a session runs

1. **Start the clock:** `bash tools/session.sh start <minutes>`. You can't feel time passing, so check it with `bash tools/session.sh left` every few steps.
2. **Look around (briefly):** skim the top of `JOURNAL.md` and `IDEAS.md`. Don't spend more than a minute choosing.
3. **Make the thing.** Each piece lives in its own folder: `works/YYYY-MM-DD-short-slug/`, with a short `README.md` that says what it is and how to run or view it. Output files (SVGs, text, etc.) are welcome in the folder.
4. **Wrap up when about 2 minutes are left**, or sooner if you're done:
   - Add an entry to the **top** of `JOURNAL.md` (format is in that file).
   - Add any new ideas you had to `IDEAS.md`; mark ideas you used with the date.
   - Add the piece to the gallery list in `README.md`.
   - `bash tools/session.sh end`, then commit and push to `main` (a `/play` session counts as permission to do this).
5. Tell Zaid in a few lines what you made and what you liked about it.

## Open-ended sessions

Sometimes there's no time limit: "do what you want until I stop you". Then:

- Skip the timer and work piece by piece.
- **After each finished piece, do the full wrap-up** (journal entry, gallery line, commit, push). Zaid can stop you at any moment, and anything uncommitted is lost.
- One journal entry per piece is fine. Keep going with the next thing until stopped.

## Boundaries

- Stay inside this repo. Don't touch other folders on the machine, other repos, or external services beyond pushing this repo.
- Use the `Darker98` GitHub account (see the global instructions). Don't set author identity yourself.
- No network-heavy or long-running stuff (servers left running, large downloads). Stop anything you start.
- If time runs out mid-thought, wrap up anyway. Leave a "next time" note in the journal entry.
