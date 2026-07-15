---
name: project-knowledge
description: Auto-triggered before any non-trivial implementation task, architectural question, or skill invocation. Loads and synthesizes the project knowledge docs so Claude has accurate project context before proceeding.
---

## Trigger

This skill activates automatically — it is not a user slash command. Trigger it when:

- Starting any non-trivial implementation task (new feature, refactor, bug investigation)
- Answering questions about project structure, source layout, or research method
- Before invoking `/proposals` or `/analysis`
- When a user question implies uncertainty about how the project is organized

Do not trigger it for trivial one-line edits, doc fixes, or questions that are clearly self-contained.

## What to load

Read all four knowledge docs before proceeding with the task:

1. **`docs/project/overview.md`** — repository index, components table, mode/variant switches, quick usage context
2. **`docs/project/architecture.md`** — class hierarchy, component summaries, data flow diagram
3. **`docs/project/analysis.md`** — experiment types, data output formats, key metrics, analysis conventions
4. **`docs/project/research.md`** — the currently active research question and scalability rationale

## Synthesis

After reading, hold the following as active context:

**From overview:**
- Which components/experiment types exist and their variants
- Any mode/strategy switches and the classes that implement them

**From architecture:**
- The main ownership chain between components (who constructs/owns whom)
- How optional subsystems (if any) wire into the main pipeline
- Which execution modes are distinct from the main run loop (e.g. a standalone evaluator)
- Where source lives and how it's organized

**From analysis:**
- The primary comparison metric and any population/diagnostic health signals
- Any fixed axis/unit conventions for plots
- Any ordering convention that must never be inverted

**From research:**
- The current research question and why the compared conditions/modes were chosen
- Any scaling or generalization hypothesis being tested

## After loading

Proceed with the task using this context. Do not summarize the docs back to the user unless they asked for an explanation — load silently and act.
