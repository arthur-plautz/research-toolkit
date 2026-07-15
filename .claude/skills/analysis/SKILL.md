---
name: analysis
description: Run analysis scripts for the exploration/analysis pipeline. Guides the user through selecting one or more analyses, collecting experiment/seed/path arguments, and executing the corresponding scripts. Reuses existing CSV data by default; only reruns scripts when explicitly asked.
---

## Purpose

This skill runs analysis scripts from `analysis/scripts/`. It always asks the user to confirm experiments/runs and seeds before running anything, reuses cached CSV data when it exists, and displays tables inline rather than generating images.

For background on experiment types, data output formats, and metric definitions, see `docs/project/analysis.md`.

**This skill's catalog is a placeholder.** Populate the table in Step 1 with this project's actual analysis scripts (name, what it produces, single- vs. multi-experiment) as they're added under `analysis/scripts/`.

---

## Workflow

### Step 1 — Present the catalog

If the user has not already specified which analysis they want, show the catalog and ask them to choose. Accept names, numbers, or natural descriptions.

```
[1]  {script_name}   {what it produces}   (single experiment | per experiment)
[2]  ...
```

The user may select multiple analyses.

---

### Step 2 — Always ask for experiments and seeds

**Always** do this step, even if the user gave a hint. Do not assume or default silently.

**2a — Discover available experiments/runs**

Run whatever lookup finds the project's experiment output directories (e.g. `find data/ -name "*.npy" | ...`) and present them as a numbered list:

```
Available experiments:
  [1] {experiment-0}
  [2] {experiment-1}
  ...

Which experiments do you want to include? (enter numbers or names)
```

For single-experiment-only analyses, ask them to pick one.

**2b — Confirm seeds/runs**

After experiments are selected, check which seeds/runs exist for the first selected experiment and ask the user to confirm which to use (all, or a subset).

---

### Step 3 — Check for existing data

Before running any script, check if a CSV for this analysis already exists in `analysis/figures/`. If a matching CSV exists, **reuse it by default** — skip script execution and go directly to Step 4. Only regenerate if the user explicitly asked to rerun or regenerate the analysis.

---

### Step 4 — Run the script (if needed)

Scripts must be run from `analysis/scripts/`, e.g.:

```bash
cd analysis/scripts && source ../../venv/bin/activate && python <script>.py <args>
```

Always pass the confirmed experiment/seed selection explicitly — never rely on script defaults for these.

---

### Step 5 — Display results

**For table analyses:**
- Display inline using the skill's helper script:
```bash
source venv/bin/activate && python .claude/skills/analysis/scripts/display_table.py \
  analysis/figures/<csv_file>.csv [analysis/figures/<csv_file2>.csv ...]
```
- Pass all relevant CSVs in one call to print them sequentially
- Do **not** link to or mention any generated image

**For visual analyses:**
- Confirm the saved image path
- Report: `Saved → analysis/figures/<filename>.png`
