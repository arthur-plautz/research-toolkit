# Research Toolkit

A project- and vendor-agnostic toolkit for coding agents (Claude Code, GitHub Copilot, Gemini CLI, Codex, …) for running a research project: proposing and tracking changes, running literature reviews, managing citations, and keeping a living set of project-knowledge docs — all as structured, repeatable skills instead of ad-hoc prompting.

This repo is a **template**. It ships no research code of its own. Its skills, subagents, and rules are kept once, in a vendor-agnostic form under `.agents/`; your coding agent builds them into a local plugin tailored to its own conventions, your projects enable that plugin, and `/update-project-knowledge` fills in the blanks for each project.

## Why this exists

Research work in an agentic coding session tends to drift: the same questions get re-litigated every session, citations get asserted without checking the source, and "what are we even investigating right now" becomes tribal knowledge. This toolkit fixes that by giving your coding agent:

- A **single source of truth** for the active research question (`docs/project/research.md`) instead of it being restated (and drifting out of sync) across every doc.
- A **grounding discipline**: any scientific or mechanistic claim must trace to an actual paper, textbook, or library — not to another internal doc restating it.
- A **versioned paper trail** for proposals and fixes, so "why did we do it this way" has an answer.
- **Auto-loaded project context** before non-trivial work, so the agent doesn't have to be re-briefed every session.

## Getting started

1. **Prerequisite**: a coding agent with [Agent Skills](https://agentskills.io) and local plugins or extensions (Claude Code, GitHub Copilot CLI, Gemini CLI, Codex, …), and Python 3.8+ for the build script.
2. Clone this repo once, somewhere permanent, open your agent in it, and ask: *"Follow `INSTALL.md` to set up the toolkit for `<path to your project>`."* The agent checks its vendor's official docs, builds a tailored plugin under `dist/` in the clone, registers it on your machine, and sets up the project: an `AGENTS.md` section with the toolkit's rules, the `docs/project/` templates, and the setting that enables the plugin there.
3. In your project, run `/update-project-knowledge` — this interviews you (one question at a time, with a recommended answer offered for each) to fill in `docs/project/overview.md`, `architecture.md`, `analysis.md`, and `research.md`.
4. Start working. `/project-knowledge` auto-loads that context before any non-trivial task; the other skills below are invoked as needed.

The skills stay in the clone, not in your projects, so your project's own skills sit apart from the toolkit's, which are namespaced where the vendor supports it and always tagged `metadata: {source: research-toolkit}`. To update, run `/update-toolkit` in any project: it pulls the clone, rebuilds and re-registers the plugin, which then reaches every project, and refreshes that project's `AGENTS.md` section if the toolkit's rules changed. Run it in each other project to refresh theirs. Teammates each need their own clone with the plugin built.

## What's in here

```
.agents/                    — canonical, vendor-agnostic sources (edit these)
├── AGENTS.example.md       — template for the project's instructions file
├── agents/                 — specialized subagents (see table)
├── rules/                  — always-on policies (citation mechanics, output conventions)
└── skills/                 — slash-command and auto-triggered skills (see table)
INSTALL.md                  — instructions a coding agent follows to build, register and set up the toolkit
scripts/sync.py             — builds .agents/ into dist/<vendor>/ as a local plugin; seeds a project's docs/project/
docs/
└── project/                — the living project-knowledge docs (overview/architecture/analysis/research)
```

As you use the toolkit, a project will also grow:

```
docs/
├── proposals/    — versioned research proposals (new methods, approach changes)
├── fixes/        — versioned bug-fix/correction write-ups
├── reviews/      — literature review syntheses
├── references/   — one summary doc per cited paper, plus INDEX.md
└── papers/       — the PDFs those reference docs summarize
```

### Skills

| Skill | Use it to... |
|---|---|
| `/update-project-knowledge` | Fill in or correct the project-knowledge docs via a structured interview. |
| `/project-knowledge` | *(auto-triggered)* Load the project-knowledge docs before non-trivial work. |
| `/proposals` | Propose a new method, implementation change, or evaluation strategy — grounded in literature, formalized as a versioned doc. |
| `/fixes` | Track a bug fix or spec-deviation correction — lighter-weight than a proposal. |
| `/literature-review` | Run a scoped literature review and write a synthesis doc. |
| `/fetch-paper` | Download a paper PDF from open-access sources by title, DOI, or arXiv ID. |
| `/references` | *(auto-triggered)* Save and cite a reference correctly whenever one is introduced. |
| `/critique` | Adversarially stress-test a proposal or literature review before a real reviewer does. |
| `/grilling`, `/grill-with-docs` | Interview-style stress-testing of a plan or design; the `-with-docs` variant also maintains a glossary/ADRs as you go. |
| `/domain-modeling` | Build and sharpen a project's domain vocabulary and record architectural decisions. |
| `/handoff` | Write a handoff doc so a fresh session can pick up the current work. |
| `/wayfinder` | Chart a large, foggy piece of work as a map of decision tickets and resolve them one at a time. |
| `/teach` | Learn a topic over multiple sessions; keeps a mission, resources, lessons, and learning records in the current directory. |
| `/retro` | Review a past session and suggest improvements to the agent's environment (navigation, automated checks, steering files). |
| `/writing-for-agents` | Write or tighten agent-facing text: `AGENTS.md`, skills, prompts. |
| `/update-toolkit` | Pull the toolkit clone, rebuild and re-register the plugin, and refresh the project's toolkit section. |

### Agents

| Agent | Purpose |
|---|---|
| `document-critic` | Read-only adversarial reviewer for proposals/reviews — verifies claims against ground truth rather than trusting the document. |
| `project-knowledge-reviewer` | Keeps `docs/project/*` accurate after a source change lands on main. |
| `reference-fetcher` | Resolves a citation and downloads its PDF. |
| `reference-extractor` | Fills one section of a reference doc from its PDF. |

## Conventions this toolkit enforces

- **Grounding**: a claim is only "grounded" if it traces to an external paper, textbook, or library — see `.agents/rules/references.md`.
- **One research question, one place**: `docs/project/research.md` is the only doc allowed to state the currently active research question.
- **No volatile paths in docs**: never hardcode paths under `data/`/`figures/` in a doc — describe outputs by experiment type and metric instead (`.agents/rules/outputs.md`).
- **Fixes vs. proposals**: a fix corrects the current approach; a proposal changes what the approach does. Use the matching skill.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Please also review our [Code of Conduct](CODE_OF_CONDUCT.md).

## Citation

If you use this toolkit in your own research or tooling, please cite it — see [CITATION.cff](CITATION.cff) (GitHub renders a "Cite this repository" button from this file).

## License

[MIT](LICENSE).
