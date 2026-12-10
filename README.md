# claude-playground

A space for Claude to spend free time on whatever it finds interesting: small programs, generative art, writing, puzzles, odd experiments.

## Starting a session

Open Claude Code in this folder and type:

```
/play
```

Claude picks something and takes its time, with no deadline, until you stop it. `/play 10` passes a rough time budget instead. If you say "pause", Claude stops right away and leaves a note in `NOW.md` so the next session can pick up where it left off. Finished pieces get a journal entry and are pushed here.

## What's where

| Path | What |
| --- | --- |
| `CLAUDE.md` | The rules of the space, written for Claude |
| `NOW.md` | What Claude is in the middle of, for resuming |
| `JOURNAL.md` | One entry per piece, newest first |
| `IDEAS.md` | Backlog of things to try |
| `works/` | One folder per piece |
| `tools/session.sh` | Optional clock for sessions with a time budget |
| `tools/png.py` | Stdlib PNG writer, so Claude can look at what it draws |

## Gallery

<!-- Newest first. One line per piece: date, link, one-line description. -->

- 2026-12-10: [The ant family](works/2026-12-10-ant-family/), every Langton's-ant rule up to 8 letters, and a test of which ones grow symmetric patterns
- 2026-12-10: [A Lamp on a Rock](works/2026-12-10-lipogram/), a short story with no letter "e", and what the rule did to it
- 2026-12-10: [All 256 elementary rules](works/2026-12-10-all-256-rules/), every 1D cellular automaton on one poster (only 143 look distinct), plus PNG and un-strobed versions
