# Installing the research toolkit

You are a coding agent setting up this toolkit for the vendor you run as (Claude Code, GitHub Copilot, Gemini CLI, Codex, …). The toolkit is installed as a **local plugin** built inside this clone; projects enable that plugin instead of holding copies of the skills. `scripts/sync.py` does the mechanical work; you verify the vendor's conventions, tailor the built plugin, and set up projects.

The canonical files live in `.agents/` and are vendor-agnostic. Never edit them while installing. Tailor only what `sync.py build` writes under `dist/`, which is gitignored and regenerated on every build.

There are two parts:

- **Part A — Build the plugin** in this clone, once per machine and vendor, and again after every `git pull` of the toolkit.
- **Part B — Set up a project**, once per project. Redo it only when Part A reports that `.agents/AGENTS.example.md` or `.agents/rules/` changed.

## Inputs

- **Vendor**: the agent product that will use the toolkit. Default to the one you are running as; ask if the user named another.
- **Target** (Part B): the project root to set up. Ask if not given. If the user only wants Part A, skip Part B.

## Step 1 — Verify the vendor's official docs (mandatory)

Before building, fetch the vendor's **official documentation** and confirm each item below. The vendor table at the end of this file is a last-known snapshot, not a source: use it only to know where to look. If the docs and the table disagree, the docs win.

Confirm, with the URL each answer came from:

1. **Local plugin mechanism**: plugin or extension, loaded from a local directory. Manifest file name, location and required fields; whether a marketplace file is needed and its format; the command that registers it on this machine; whether it is loaded live from the directory or cached (and how to refresh it).
2. **Plugin skills**: directory inside the plugin, how they are named or namespaced, how they are invoked (`/name`, `/plugin:name`, `$name`, …), how a skill is made manual-only, and which wins when a project skill has the same name.
3. **Plugin subagents**: whether a plugin can ship them; directory, file suffix, format, frontmatter fields, tool names, model identifiers, how they are named once loaded, and whether a caller can set a subagent's model per call.
4. **Project enablement**: a committed file that enables the plugin for one repository (project settings), if any.
5. **Instructions file**: the file loaded every session (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, …) and its import syntax, if any.
6. **Always-on rules**: whether a plugin can ship always-on context or rules.
7. **Plan mode**: whether it has a read-only planning mode, and what it is called.

If you cannot reach the official docs, **stop** and tell the user. Do not install from memory or from the table alone.

Show the user the confirmed answers with their URLs before Step 2.

## Part A — Build the plugin

### Step 2 — Build

From this clone, pass the subagent suffix from Step 1:

```sh
python3 scripts/sync.py build --vendor <vendor> [--agents-ext <suffix>]
```

It wipes and regenerates `dist/<vendor>/`:

- `dist/<vendor>/` is the **marketplace root** (for vendors that need one).
- `dist/<vendor>/research-toolkit/` is the **plugin root**, holding `skills/`, `agents/`, `rules/` and `AGENTS.example.md`. Canonical `.agents/...` paths are rewritten to absolute paths inside it, and every `SKILL.md` carries `metadata: {source: research-toolkit}`.
- `dist/<vendor>/research-toolkit/build.json` records the vendor, this clone's path and the toolkit commit it was built from. The `update-toolkit` skill reads it to find the clone; keep it in the plugin root.

### Step 3 — Tailor the plugin

Rewrite only what the vendor needs. Keep every step, rule and meaning intact. The canonical files use these conventions; translate each one using the answers from Step 1:

| Canonical form | Tailor to |
|---|---|
| Subagent frontmatter `tools:` from `read`, `edit`, `search`, `execute`, `execute(<command>)`, `web`, `agent` | The vendor's tool names. If it cannot scope a command, widen `execute(<command>)` to the plain shell tool and say so in the body. |
| Subagent frontmatter `model:` `fast` / `balanced` / `strong` | The vendor's cheapest / mid-tier / most capable model identifier, or remove the field if the vendor has no per-agent model. |
| "Spawn the `<name>` subagent" | The vendor's mechanism for invoking that subagent, using its name as loaded from the plugin (it may be namespaced, e.g. `research-toolkit:<name>`). |
| A per-call **Model tier** table (`/references`) | The vendor's per-call model parameter and identifiers, or drop the table and keep the fallback sentence if it has none. |
| `AGENTS.md` | The vendor's instructions file, if it does not read `AGENTS.md`. |
| `/skill-name` | The vendor's invocation syntax for a plugin skill. |
| "**Enter plan mode** (a question-only phase …)" | The vendor's planning mode by name, or keep the parenthetical definition if it has none. |
| `disable-model-invocation: true` | Keep it if the vendor honors it. Otherwise express manual-only the vendor's way (for Codex, `agents/openai.yaml` with `policy: allow_implicit_invocation: false` inside the skill), or remove it. |

Then:

- **Manifests**: write the vendor's plugin manifest in the plugin root and, if the vendor needs one, a marketplace file in the marketplace root whose single entry points at `./research-toolkit`. Name the plugin and the marketplace `research-toolkit`. List the agent files explicitly if the vendor requires it.
- **Subagents in another format** (e.g. TOML): convert each `agents/*` file into the vendor's format in the plugin, putting the Markdown body where the vendor expects the agent's instructions, and delete the Markdown original.
- **Plugins cannot ship subagents**: install each converted subagent where the vendor loads user-level subagents, and list them in your report. If the vendor has no subagents at all, rewrite each "Spawn the `<name>` subagent" step so the main agent performs it, reading `agents/<name>` from the plugin instead. Report each downgrade.
- **Vendored skills** (those listed in `skills-lock.json`): tailor frontmatter only, never the body.
- **Ownership marker**: keep `metadata: {source: research-toolkit}` in every `SKILL.md`; it is how agents tell toolkit skills from the project's own. Remove it only if the vendor rejects the `metadata` field, and report that.
- Validate the plugin with the vendor's validator, if it has one.

### Step 4 — Register on this machine

Run the vendor's command to register the marketplace or plugin from `dist/<vendor>/`, at user scope. Prefer a mechanism that loads the directory live, so a rebuild reaches every project without reinstalling. If it is cached, tell the user the refresh command to run after each rebuild. If registration must happen outside this session (an interactive-only command), give the user the exact command.

On a rebuild, re-register only if Step 1 says the vendor caches. Then compare the previous `build.json`'s `source_commit` (note it before Step 2, which wipes it) with the new one (`git diff <old>..HEAD --stat -- .agents/AGENTS.example.md .agents/rules`) and tell the user which projects need Part B again.

## Part B — Set up a project

### Step 5 — Project files

```sh
python3 scripts/sync.py project --target <target>
```

It creates any missing `docs/project/*.md` and never overwrites one.

Then, in the target:

- **Instructions file**: build the toolkit section from `dist/<vendor>/research-toolkit/AGENTS.example.md` (replace `{project}` with the project name), with each `rules/*.md` inlined under its own heading, since plugins cannot ship always-on rules. Write it to the target's `AGENTS.md`, or, if one exists, between `<!-- research-toolkit:start <commit> -->` and `<!-- research-toolkit:end -->`, replacing that block if present. `<commit>` is the `source_commit` from the plugin root's `build.json`. If the vendor loads another file, make it import or point to `AGENTS.md` using the vendor's syntax.
- **No machine paths in committed files**: the instructions file is committed, so replace every absolute `dist/` path in the toolkit section with a name the agent can resolve anywhere: a skill by name (the `project-knowledge` skill), a rule by its heading in the same file (the References section below), a skill's own file by the skill and relative path (the `references` skill's `templates/reference.md`).
- **Enable the plugin** for the project in the vendor's committed project settings, if Step 1 found one, merging into any existing file. If the vendor has none, tell the user it is enabled for every project on this machine, or give the vendor's per-workspace enable command.
- **Earlier copy-based install**: if the target has `.research-toolkit.json`, it was set up by copying. The copied skills would now load alongside the plugin's. List the files it names, ask the user, and delete them and the manifest only on a yes.
- If a project skill shares a name with a toolkit skill and the vendor does not namespace plugin skills, tell the user which one wins.

Commit nothing; the user decides.

## Step 6 — Report

Tell the user: the vendor docs consulted (URLs), the plugin and marketplace roots, the registration command used, every tailoring decision that dropped or widened something (model tiers, scoped commands, subagents installed elsewhere or inlined), and, for Part B, the files created or changed in the target and how teammates enable the plugin (each needs a toolkit clone with Part A done).

## Vendor snapshot (last verified 2026-12-02)

Hints for Step 1 only. Re-verify every row against the linked docs.

| Vendor | Plugin, marketplace and registration | Skills and subagents | Project enablement and context | Docs |
|---|---|---|---|---|
| Claude Code | `.claude-plugin/plugin.json` in the plugin root (`name` required; `agents` must list files); `.claude-plugin/marketplace.json` in the marketplace root (`name`, `owner`, `plugins[{name, source}]`); `claude plugin marketplace add <dir>`; a relative-path plugin in a local marketplace loads live (`/reload-plugins`) | Skills `/research-toolkit:<name>`; `disable-model-invocation`, `argument-hint`; agents `research-toolkit:<name>`, tools `Read Edit Write Bash Grep Glob WebFetch WebSearch`, models `haiku`/`sonnet`/`opus`/`inherit`; Agent tool takes `subagent_type` and a per-call `model` | `enabledPlugins` (`"research-toolkit@research-toolkit": true`) in `.claude/settings.json`; plugins cannot ship `CLAUDE.md` or rules; `CLAUDE.md` with `@path` imports, or `AGENTS.md` only when no `CLAUDE.md` exists; plan mode | code.claude.com/docs/en/plugins-reference, /plugin-marketplaces, /plugins/loading, /sub-agents, /memory |
| GitHub Copilot CLI | `plugin.json` (legacy format, no `$schema`; `.claude-plugin/plugin.json` is also read) with `skills`/`agents` paths; `marketplace.json` in the marketplace root; `copilot plugin marketplace add <dir>`; path plugins in a local marketplace load live | Skills not namespaced, project skills shadow plugin ones; agents `*.agent.md` | `enabledPlugins` in `.github/copilot/settings.json`; `AGENTS.md`, `.github/copilot-instructions.md` | docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference, …/cli-config-dir-reference |
| Gemini CLI | `gemini-extension.json` in the plugin root (`name` matches the directory); `gemini extensions link <dir>` (symlink, live after restart) | `skills/` and `agents/` (preview) at the extension root; project and user skills shadow extension skills; subagents cannot call subagents | No committed setting; `gemini extensions disable --scope user` then `enable --scope workspace` per project; `contextFileName` ships always-on context; `GEMINI.md` by default | geminicli.com/docs/extensions/reference/, /docs/cli/skills/, /docs/core/subagents/ |
| Codex | `.codex-plugin/plugin.json` (`name`, `version`, `description`, `author.name`, `interface`); `.agents/plugins/marketplace.json` in the marketplace root with `source.path`; `codex plugin marketplace add <dir>`; cached, refresh with `codex plugin marketplace upgrade` and a restart | Skills `$name`; manual-only via `agents/openai.yaml`; plugins cannot ship subagents (user-level `~/.codex/agents/*.toml`) | `[plugins."research-toolkit@research-toolkit"] enabled = true` in `.codex/config.toml`; `AGENTS.md` | developers.openai.com/codex/plugins/build/, learn.chatgpt.com/docs/plugins |
