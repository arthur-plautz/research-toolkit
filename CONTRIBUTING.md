# Contributing

Thanks for considering a contribution to this toolkit.

## Before you start

- **Bug or correction?** Open an issue using the bug report template, or (if you're working inside an agent session on this repo) use the `/fixes` skill to formalize it.
- **New skill, agent, or approach change?** Open an issue using the feature request template first, so the direction can be agreed before you invest in a PR. Inside a session, `/proposals` produces a versioned write-up of the same thing.

## Making a change

1. Fork the repo and create a branch off `main`.
2. Keep changes scoped — one skill/agent/doc concern per PR is easier to review than a bundle of unrelated tweaks.
3. Edit the canonical files under `.agents/` only — never an installed vendor copy (`.claude/`, `.github/skills/`, …), which is generated and gitignored. Keep them vendor-agnostic: no vendor tool or model names, no vendor directories, and use the conventions in `INSTALL.md` Step 3 (`model: fast|balanced|strong`, neutral `tools:`, "Spawn the `<name>` subagent", `AGENTS.md`). Reference a skill's own files by paths relative to the skill, and other toolkit files by their `.agents/...` path. Skills copied from upstream (listed in `skills-lock.json`) stay byte-for-byte as upstream.
4. If you're changing a skill's behavior, update its `SKILL.md` frontmatter `description` if the trigger conditions changed.
5. If you're adding a new skill or agent, add it to the tables in `README.md`.
6. Install with `INSTALL.md` and run through the golden path of anything you touched in an actual agent session before opening the PR — these are prompt/config files, not compiled code, so "it parses" isn't the same as "it works."

## Pull requests

- Describe *why* the change is needed, not just what changed — the frontmatter `description` fields already say what a skill does.
- Reference the issue it resolves, if any.
- Keep the diff minimal — avoid reformatting or restructuring files you're not otherwise changing.

## Style

- No unrequested abstractions or speculative flexibility — skills and agents here follow a "shortest thing that works" ethos.
- Markdown only, no trailing whitespace, no emoji unless the file already uses them intentionally.

## Code of Conduct

This project follows the [Code of Conduct](CODE_OF_CONDUCT.md). By participating, you agree to abide by it.
