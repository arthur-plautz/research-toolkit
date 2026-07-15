---
name: read-aloud
description: Reads a document aloud through local speakers using Piper (offline neural TTS). Claude rewrites the doc into narration-ready prose (tables and figures replaced with a short spoken description, code fences dropped), splits it into per-section chunks, then plays them in order.
---

## Purpose

Read a document (proposal, reference summary, paper notes, etc.) out loud locally, without a table of `|` cells or a code block ever being spoken verbatim.

Uses [Piper](https://github.com/rhasspy/piper) (MIT-licensed, offline neural TTS) in its own venv under this skill directory — no system-wide install, no network calls at speak time, no data leaves the machine. The small/"low" quality tier voice model is used (cheap: fast, ~60MB, still far clearer than `espeak`/`spd-say`'s default robotic voice).

Run `setup.sh` once (idempotent) before first use — it creates `.venv/`, installs `piper-tts`, and downloads the voice model into `models/`. Both are gitignored; regenerate with `setup.sh` on a fresh clone.

## Workflow

### Step 1 — Get the document

Read the target file with the `Read` tool.

### Step 2 — Rewrite into narration text (Claude does this, not a script)

Produce plain prose suitable for listening:

- Drop fenced code blocks entirely, or replace with a one-line spoken gloss ("a short Python snippet showing X") only if it's load-bearing for understanding what follows.
- Replace markdown tables with a short spoken summary of what the table shows (e.g. "The table compares three conditions on final score and steps-to-convergence.") — do not read cell-by-cell.
- Replace images/figures with a one-line spoken description if the surrounding text doesn't already explain them.
- Strip markdown syntax (`#`, `**`, `|`, link brackets) since it isn't natural speech — keep the words.
- Keep section order. Split at `##`/`###` headings into separate chunks so long docs play as sequential files rather than one giant blob.

### Step 3 — Write chunks

Write each chunk as a plain `.txt` file to the scratchpad directory, numbered in order (`01-intro.txt`, `02-method.txt`, ...).

### Step 4 — Play them

```bash
.claude/skills/read-aloud/speak.sh <scratchpad>/*.txt
```

This plays each file in order via `spd-say -w`, printing which section is currently speaking. Ctrl-C stops it at any point (no background process is left running).
