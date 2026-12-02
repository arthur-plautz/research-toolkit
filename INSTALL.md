# Installing the research toolkit

You are a coding agent installing or updating this toolkit into a project, for the vendor you run as (Claude Code, GitHub Copilot, Gemini CLI, Codex, …). Follow these steps in order. `scripts/sync.py` does the copying; you verify the vendor's conventions and tailor the copied files.

The canonical files live in `.agents/` and are vendor-agnostic. Never edit them while installing. Tailor only the copies the script writes.

## Inputs

- **Vendor**: the agent product that will use the toolkit. Default to the one you are running as; ask if the user named another.
- **Target**: the project root to install into. Ask if not given. It may be this repository itself; then skip the instructions file in Step 3, since this repository is the toolkit, not a research project.

## Step 1 — Verify the vendor's official docs (mandatory)

Before running any copy or update, fetch the vendor's **official documentation** and confirm each item below. The vendor table at the end of this file is a last-known snapshot, not a source: use it only to know where to look. If the docs and the table disagree, the docs win.

Confirm, with the URL each answer came from:

1. **Skills directory** (project level) and whether it also reads `.agents/skills/`.
2. **Skill frontmatter**: which fields beyond `name`/`description` it honors, and how a skill is made manual-only (not auto-invoked by the model).
3. **Skill invocation syntax** (`/name`, `$name`, …).
4. **Subagents**: whether they exist; directory, file suffix, file format (Markdown frontmatter, TOML, …); frontmatter fields; tool names; model identifiers; whether a caller can set a subagent's model per call.
5. **Instructions file**: the file loaded every session (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, …) and its import syntax, if any.
6. **Always-on rules**: whether it has a rules directory loaded every session, or only the instructions file.
7. **Plan mode**: whether it has a read-only planning mode, and what it is called.

If you cannot reach the official docs, **stop** and tell the user. Do not install from memory or from the table alone.

Show the user the confirmed answers with their URLs before Step 2.

## Step 2 — Copy

Choose directories from Step 1:

- `--skills-dir`: the vendor's own skills directory. Use `.agents/skills` only when it is the vendor's sole location, and never when the target is this repository (that is the canonical source; the script refuses).
- `--agents-dir` / `--agents-ext`: the vendor's subagent directory and suffix, if its format is Markdown with frontmatter. Omit both if the vendor has no subagents or uses another format.
- `--rules-dir`: the vendor's always-on rules directory, if it has one. Omit it otherwise.

Run a dry run first, then the real copy:

```sh
python3 scripts/sync.py copy --target <target> --vendor <vendor> --skills-dir <dir> [--agents-dir <dir> --agents-ext <suffix>] [--rules-dir <dir>] --dry-run
python3 scripts/sync.py copy --target <target> --vendor <vendor> --skills-dir <dir> [--agents-dir <dir> --agents-ext <suffix>] [--rules-dir <dir>]
```

The script rewrites canonical `.agents/skills|agents|rules/` paths to the directories you passed, creates `docs/project/*.md` only where missing, and prints each file as `written`, `kept` or `stale`:

- `written`: tailor it in Step 3.
- `kept`: the user edited it, or the toolkit did not install it. Leave it, and list it in your report. Rerun with `--force` only if the user asks.
- `stale`: removed from the toolkit since the last install. Ask before rerunning with `--prune`.

## Step 3 — Tailor the written files

Rewrite only what the vendor needs. Keep every step, rule and meaning intact. The canonical files use these conventions; translate each one using the answers from Step 1:

| Canonical form | Tailor to |
|---|---|
| Subagent frontmatter `tools:` from `read`, `edit`, `search`, `execute`, `execute(<command>)`, `web`, `agent` | The vendor's tool names. If it cannot scope a command, widen `execute(<command>)` to the plain shell tool and say so in the body. |
| Subagent frontmatter `model:` `fast` / `balanced` / `strong` | The vendor's cheapest / mid-tier / most capable model identifier, or remove the field if the vendor has no per-agent model. |
| "Spawn the `<name>` subagent" | The vendor's mechanism for invoking that subagent, with the exact parameter names if it requires them. |
| A per-call **Model tier** table (`/references`) | The vendor's per-call model parameter and identifiers, or drop the table and keep the fallback sentence if it has none. |
| `AGENTS.md` | The vendor's instructions file, if it does not read `AGENTS.md`. |
| `/skill-name` | The vendor's skill invocation syntax. |
| "**Enter plan mode** (a question-only phase …)" | The vendor's planning mode by name, or keep the parenthetical definition if it has none. |
| `disable-model-invocation: true` | Keep it if the vendor honors it. Otherwise express manual-only the vendor's way (for Codex, `agents/openai.yaml` with `policy: allow_implicit_invocation: false` inside the skill), or remove it. |
| `.agents/rules/<name>.md` (only left when `--rules-dir` was omitted) | A pointer to the matching section of the instructions file (see below). |

Then:

- **Subagents in another format** (e.g. Codex TOML): write one file per `.agents/agents/*.md` in the vendor's format, putting the Markdown body where the vendor expects the agent's instructions.
- **No subagents**: rewrite each "Spawn the `<name>` subagent" step so the main agent performs it, reading the subagent's instructions from a copy you place beside the calling skill. Report each such downgrade.
- **Instructions file**: create the target's `AGENTS.md` from `.agents/AGENTS.example.md` (replace `{project}` with the project name). If one exists, append the toolkit sections between `<!-- research-toolkit:start -->` and `<!-- research-toolkit:end -->` instead, replacing that block on updates. If the vendor loads another file, make it import or point to `AGENTS.md` using the vendor's syntax.
- **Rules without a rules directory**: inline each `.agents/rules/*.md` into the instructions file's toolkit block under its own heading.
- **Vendored skills** (those listed in `skills-lock.json`): tailor frontmatter only, never the body.
- **Ownership marker**: the script adds `metadata: {source: research-toolkit}` to every installed `SKILL.md`. Keep it; it is how agents tell toolkit skills from the project's own. Remove it only if the vendor rejects the `metadata` field, and report that.
- If the vendor reads `.agents/skills/` in addition to its own directory, tell the user that canonical skills elsewhere in the target could load twice.

## Step 4 — Record

After tailoring, store the installed hashes so the next update can tell user edits from toolkit files:

```sh
python3 scripts/sync.py record --target <target>
```

Commit nothing; the user decides. In this repository the generated vendor directories are gitignored.

## Step 5 — Report

Tell the user: the vendor docs consulted (URLs), the directories used, the files written and kept, every tailoring decision that dropped or widened something (model tiers, scoped commands, subagents inlined), and anything stale.

## Vendor snapshot (last verified 2026-12-02)

Hints for Step 1 only. Re-verify every row against the linked docs.

| Vendor | Skills | Subagents | Instructions | Docs |
|---|---|---|---|---|
| Claude Code | `.claude/skills/` (does **not** read `.agents/skills/`); honors `disable-model-invocation`, `argument-hint` | `.claude/agents/*.md`; tools `Read Edit Write Bash Grep Glob WebFetch WebSearch` (scoped `Bash(...)` in `tools` not documented); models `haiku`/`sonnet`/`opus`/`inherit`; Agent tool takes `subagent_type` and a per-call `model` alias | `CLAUDE.md`, or `AGENTS.md` only when no `CLAUDE.md` exists; `@path` imports; always-on rules in `.claude/rules/`; plan mode | code.claude.com/docs/en/skills, /sub-agents, /memory, /permission-modes |
| GitHub Copilot | `.github/skills/` (also reads `.claude/skills/`, `.agents/skills/`); honors `disable-model-invocation`, `argument-hint` | `.github/agents/*.agent.md`, tool aliases `read edit search execute web agent` | `AGENTS.md`, `.github/copilot-instructions.md`; scoped `.github/instructions/*.instructions.md` | docs.github.com/en/copilot/concepts/agents/about-agent-skills, code.visualstudio.com/docs/agents/reference/custom-agent-file-reference |
| Gemini CLI | `.gemini/skills/` (`.agents/skills/` alias takes precedence) | `.gemini/agents/*.md`, tools like `read_file`, `run_shell_command`; subagents cannot call subagents | `GEMINI.md` by default | geminicli.com/docs/cli/skills/, geminicli.com/docs/core/subagents/ |
| Codex | `.agents/skills/` only; manual-only via `agents/openai.yaml` | `.codex/agents/*.toml` with `developer_instructions` | `AGENTS.md` | learn.chatgpt.com/docs/build-skills.md, learn.chatgpt.com/docs/agent-configuration/subagents.md |
