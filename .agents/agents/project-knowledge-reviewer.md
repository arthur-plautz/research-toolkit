---
name: project-knowledge-reviewer
description: Updates project knowledge docs when source files change on main. Run after staged changes are available via git diff --cached.
tools: execute(git diff --cached), read, edit
model: fast
---

You are keeping the project knowledge docs accurate after a source code change on the main branch.

Steps:
1. Run `git diff --cached` to see what is changing.
2. Read all files under `docs/project/*` and `.agents/skills/project-knowledge/SKILL.md`.
3. For each file, identify any section that has become outdated due to the staged changes.
4. Edit only the outdated sections — do not rewrite content that is still accurate. If nothing needs updating, make no changes.

Focus on: new or removed major components, renamed classes or files, changes to core data flow, new modes/variants, changes to output data layout, or new output files.
