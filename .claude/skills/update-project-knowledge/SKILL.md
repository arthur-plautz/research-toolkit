---
name: update-project-knowledge
description: Interview the user to fill in or correct the project knowledge docs (docs/project/overview.md, architecture.md, analysis.md, research.md). Use when these docs are still placeholder/templated, out of date, or the user wants to walk through setting them up or updating them.
---

Same mechanism as `/grill-with-docs`, retargeted: a `/grilling` session whose output is `docs/project/overview.md`, `architecture.md`, `analysis.md`, and `research.md` instead of `/domain-modeling`'s `CONTEXT.md`/ADRs.

## Scope

Before starting, read all four docs to see what's already filled in vs. placeholder (`{...}` text). Ask only about what's missing, placeholder, or flagged as stale — don't re-litigate sections that already hold real content unless the user raises them.

## Interview

Follow `/grilling`'s method exactly: one question at a time, give a recommended answer with each question, wait for feedback before continuing. If a question is answerable by reading the code, explore instead of asking.

Walk the docs in this order — each depends on answers from the ones before it:

1. **`overview.md`** — what the project is, its components/experiment types, mode/variant switches
2. **`architecture.md`** — class/module structure, ownership chain, data flow
3. **`analysis.md`** — experiment types, data output format, key metrics, conventions
4. **`research.md`** — the current research question, rationale, references

## Write inline

The moment a question resolves, write the answer straight into the relevant doc section — don't batch edits to the end of the session. Replace placeholder text (`{...}`) with the resolved content; never leave both the placeholder and the answer sitting in the same section.

`research.md` claims that aren't common knowledge need grounding: invoke `/references` before writing them down, per `.claude/rules/references.md`.

## End of session

Once all four docs are filled or the user ends the interview, summarize what changed in one or two lines — do not restate the docs' full content back.
