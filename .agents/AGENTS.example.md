# {project}

What is currently being investigated is not fixed — see `docs/project/research.md`, the single source of truth for the active research question.

- Repository index, quick usage context: `docs/project/overview.md`
- Source layout, class structure, data flow (unbiased, no research framing): `docs/project/architecture.md`
- Experiment types, metrics, data outputs, analysis conventions: `docs/project/analysis.md`
- Currently active research question and rationale: `docs/project/research.md`
- Project context synthesis (auto-triggered): `.agents/skills/project-knowledge/SKILL.md`

## Research Capabilities

To propose a new method, implementation change, approach shift, or alternative validation strategy, invoke the `/proposals` skill. It guides discovery (grounded in `/references`), confirms intent with the user, enters plan mode to elicit details, and formalizes a versioned document in `docs/proposals/`. Also use it to view or edit existing proposals.

To track a bug fix or implementation correction (behavior that deviates from spec, an unscaled constant, a broken invariant, a paper-reproducibility mismatch) rather than a new method or alternative, invoke the `/fixes` skill instead. It's a lighter-weight version of `/proposals` — short confirmation, brief plan-mode Q&A, and a smaller document in `docs/fixes/`. Use `/proposals` if the change introduces a new approach; use `/fixes` if it corrects the current one.

To download a paper PDF from open-access sources and save it to `docs/papers/`, invoke the `/fetch-paper` skill. Accepts an arXiv ID, DOI, or title. Resolves metadata via Semantic Scholar/OpenAlex/Unpaywall, downloads the PDF with the correct slug filename, and optionally creates a reference doc skeleton.

## Toolkit skills

Skills whose frontmatter has `metadata: {source: research-toolkit}` come from the research toolkit plugin, which is rebuilt on every toolkit update. Do not edit them; put project-specific behavior in this file or in a skill of the project's own, and changes to the toolkit itself in its `.agents/` sources.

## Git restrictions

**DO NOT execute `git commit` or `git push` without explicit user authorization.** These operations are destructive and affect shared state. The user must explicitly approve any commit or push before execution. This applies even if the user has previously approved similar operations — always confirm first.

## Analysis conventions

See `docs/project/analysis.md` for experiment types, metric definitions, data output formats, and descriptions.

## Scientific grounding

**"Grounded in literature" means grounded in an actual paper, textbook, or library — not in an internal project doc.** A claim is grounded only when the concept it relies on is itself discussed, framed, or explained in a cited external source. Citing a paper *elsewhere* in the repo, or restating the claim inside a project markdown file (`research.md`, `CONTEXT.md`, a proposal, etc.), does not itself constitute grounding — those files may state and cross-reference a grounded claim, but the grounding itself must trace to the external source. This applies to every document and every response containing a scientific or methodological claim, not just `/proposals` or `/references` output. See `.agents/rules/references.md` for citation mechanics.

## Research context

- Papers in `docs/papers/`
- Research notes in `research/`
- `docs/proposals/` — versioned research proposals
- `docs/fixes/` — versioned bug-fix/correction documents
- `docs/references/` — reference summary documents
