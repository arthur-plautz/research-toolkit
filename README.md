# Research Toolkit

A project-agnostic [Claude Code](https://claude.com/claude-code) toolkit for running a research project: proposing and tracking changes, running literature reviews, managing citations, and keeping a living set of project-knowledge docs — all as structured, repeatable skills instead of ad-hoc prompting.

This repo is a **template**. It ships no research code of its own — drop its `.claude/` and `docs/project/` directories into a research project (or start a new one from this repo) and use `/update-project-knowledge` to fill in the blanks for that project.

## Why this exists

Research work in an agentic coding session tends to drift: the same questions get re-litigated every session, citations get asserted without checking the source, and "what are we even investigating right now" becomes tribal knowledge. This toolkit fixes that by giving Claude Code:

- A **single source of truth** for the active research question (`docs/project/research.md`) instead of it being restated (and drifting out of sync) across every doc.
- A **grounding discipline**: any scientific or mechanistic claim must trace to an actual paper, textbook, or library — not to another internal doc restating it.
- A **versioned paper trail** for proposals and fixes, so "why did we do it this way" has an answer.
- **Auto-loaded project context** before non-trivial work, so Claude doesn't have to be re-briefed every session.

## Getting started

1. **Prerequisite**: [Claude Code](https://claude.com/claude-code) installed and authenticated.
2. Copy `.claude/` and `docs/project/` into your project (or clone this repo as the start of a new one).
3. Copy `.claude/CLAUDE.example.md` to `.claude/CLAUDE.md` and replace `{project}` at the top with your project's name — only `CLAUDE.md` is auto-loaded by Claude Code, so the example file is inert until you do this.
4. Run `/update-project-knowledge` — this interviews you (one question at a time, with a recommended answer offered for each) to fill in `docs/project/overview.md`, `architecture.md`, `analysis.md`, and `research.md`.
5. Start working. `/project-knowledge` auto-loads that context before any non-trivial task; the other skills below are invoked as needed.

## What's in here

```
.claude/
├── CLAUDE.md              — entry point: points Claude at the docs and skills below
├── agents/                 — specialized subagents (see table)
├── rules/                  — always-on policies (citation mechanics, output conventions)
└── skills/                 — slash-command and auto-triggered skills (see table)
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
| `/writing-for-agents` | Write or tighten agent-facing text: `CLAUDE.md`, skills, prompts. |

### Agents

| Agent | Purpose |
|---|---|
| `document-critic` | Read-only adversarial reviewer for proposals/reviews — verifies claims against ground truth rather than trusting the document. |
| `project-knowledge-reviewer` | Keeps `docs/project/*` accurate after a source change lands on main. |
| `reference-fetcher` | Resolves a citation and downloads its PDF. |
| `reference-extractor` | Fills one section of a reference doc from its PDF. |

## Conventions this toolkit enforces

- **Grounding**: a claim is only "grounded" if it traces to an external paper, textbook, or library — see `.claude/rules/references.md`.
- **One research question, one place**: `docs/project/research.md` is the only doc allowed to state the currently active research question.
- **No volatile paths in docs**: never hardcode paths under `data/`/`figures/` in a doc — describe outputs by experiment type and metric instead (`.claude/rules/outputs.md`).
- **Fixes vs. proposals**: a fix corrects the current approach; a proposal changes what the approach does. Use the matching skill.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Please also review our [Code of Conduct](CODE_OF_CONDUCT.md).

## Citation

If you use this toolkit in your own research or tooling, please cite it — see [CITATION.cff](CITATION.cff) (GitHub renders a "Cite this repository" button from this file).

## License

[MIT](LICENSE).
