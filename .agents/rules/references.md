# References

These rules apply unconditionally to all documents and responses that contain citations or scientific claims.

## What counts as grounded

Per `CLAUDE.md`'s Scientific grounding rule: only an external paper, textbook, or library counts as grounding. A concept must be actually discussed there — not merely name-dropped — and an internal project doc restating or cross-referencing the claim never substitutes for that. Before citing a source for a claim, confirm the source's own text (abstract, method, or discussion section) actually makes that claim.

## Inline citation style

Use **Author et al. (Year)** inline for three or more authors, **Author & Author (Year)** for two, **Author (Year)** for one. Examples:

- "Evolution Strategies (Salimans et al., 2017) use symmetric sampling..."
- "The proposed method (Author & Author, Year) constructs..."

Do not use bracket or footnote style (`[1]`, `[Sal17]`).

## References section

Every document or response that contains at least one cited claim **must end with a References section** using this table:

```markdown
## References

| # | Title | Authors | Year | Venue | Relevance |
|---|-------|---------|------|-------|-----------|
| 1 | Title | Author et al. | 2020 | Conference/Journal | Why cited here |
```

If no claims are cited (pure implementation notes, checklists, config docs), omit the section entirely.

## Reference summary documents

Whenever a new reference is cited, immediately create `docs/references/{slug}.md` using the template at `.claude/skills/references/templates/reference.md`. Do not wait for user confirmation.

The slug format is `{authors}-{year}-{short-title}` in kebab-case.
