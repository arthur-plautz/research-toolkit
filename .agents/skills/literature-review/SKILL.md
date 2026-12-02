---
name: literature-review
description: Runs a structured literature review on a given topic — refines scope through interrogation, searches broadly for ~10 strictly relevant sources with direct application to the discussion, persists them via /fetch-paper and /references, and writes a synthesis document under docs/reviews/. Also used to view or edit existing reviews.
---

## Purpose

This skill produces a literature review: a scoped survey of what the published record says about a specific topic, backed by persisted sources (`docs/papers/`, `docs/references/`) and a synthesis document (`docs/reviews/`). The deliverable is a review of the literature itself — not a proposed change to this project.

**Reuse, don't reimplement:** this skill never fetches a PDF or writes a reference doc itself — it always delegates to `/fetch-paper` and `/references`, which already own that pipeline (dedup against `docs/references/INDEX.md`, slug format, extraction agents).

---

## When to invoke

- User asks to review, survey, or summarize the literature on a topic
- User wants to view, update, or refer back to an existing review
- Invoke explicitly: `/literature-review` or `/literature-review edit <review-id>`

---

## Flow

```
Phase 0: Scoping        →  plan mode → interrogate topic scope, meaning, background
Phase 1: Search plan     →  present search terms & criteria → confirm before searching
Phase 2: Broad search    →  search widely → filter to ~10 strictly relevant sources → confirm shortlist
Phase 3: Persist         →  /fetch-paper + /references for each confirmed source
Phase 4: Formalization   →  write review document to docs/reviews/
Phase 5: Edit mode       →  (optional) read existing review → targeted edits
```

---

## Phase 0 — Scoping (Plan Mode)

**Enter plan mode** (a question-only phase: ask the user, edit no files) as soon as a topic is named. A vague topic produces a vague search — this phase exists to prevent that.

Ask targeted questions — do not ask for anything inferable from context (e.g. `docs/project/research.md`, existing proposals, existing reviews):

1. **Meaning**: "When you say '{topic}', what specifically do you mean — is there a narrower formulation (a method, a metric, a comparison) you have in mind?"
2. **Background**: "What's driving this review — a design decision, a proposal you're weighing, a gap you noticed? This shapes which sources count as 'directly applicable' versus merely adjacent."
3. **Boundaries**: "What should the search explicitly exclude? (e.g. a related subfield, a method already covered in an existing review or proposal, an era of work no longer relevant.)"
4. **Comparison axis**: "Should sources be organized by sub-theme, by chronology/lineage, or by competing approaches?" — this decides the Review section's structure in Phase 4.

**The Background answer is scoping input only — it must never surface in the written document.** It shapes which sources get searched for and which count as "directly applicable" (Phase 1/2), but the review itself is a synthesis of the literature, not of this project. See the Objectivity guardrail in Phase 4: the document may not name a proposal, another internal doc, this project, or any project-specific decision it is informing.

Summarize the refined scope in one sentence and ask: **"Does this scope match what you want reviewed?"**

**Checkpoint:** User confirms the scope sentence before any search begins.

---

## Phase 1 — Search plan

Before searching, state:

- The search terms/queries to be used (derived from the confirmed scope, not the raw topic)
- The relevance criteria from `/references` (direct relevance, strength of connection, academic standing) as the filter that will bring the candidate pool down to strictly relevant sources
- The target count: **~10 sources**, fewer if the scoped topic is narrow and fewer genuinely qualify — never pad with loosely related sources to hit the number (per `/references`: "prefer fewer, highly relevant references over a broad list of loosely related ones")

Ask: **"Proceed with this search?"**

**Checkpoint:** User approves the search plan before Phase 2 begins.

---

## Phase 2 — Broad search

1. Search broadly (web search, Semantic Scholar/OpenAlex queries as used by `/fetch-paper`'s resolution phase) using the confirmed terms. Cast wider than 10 — the goal is a candidate pool to filter down, not a first-10-hits list.
2. Apply the `/references` relevance criteria to every candidate. Discard anything that is only superficially related or whose connection to the scoped topic requires a stretch.
3. **The ~10-source count is exclusive to sources that directly solve, apply to, or are demonstrated on the scoped topic itself** — not sources that merely discuss an adjacent mechanism, technique, or theory in general terms. A general survey/method paper that never touches the scoped topic concretely (e.g., a curriculum-learning paper tested only on an unrelated domain, when the topic is a specific environment) does not count toward the 10, even if it is genuinely good supporting context. Such papers may still be cited in the Review section where they provide real support for a specific claim, and may still appear in the References table alongside the 10 — they just aren't counted against the target when judging whether the shortlist is "exclusive enough." When in doubt whether a candidate is direct or merely adjacent, ask the user rather than silently including or excluding it.
4. Check `docs/references/INDEX.md` for candidates already covered — keep them in the shortlist (they still count toward the 10) but they will skip Phase 3's fetch step.
5. Present the shortlist — title, authors, year, one-line reason for inclusion, and whether each is a direct-topic source (counted toward the 10) or a supporting/adjacent source (not counted) — and ask: **"Confirm this source list, or should any be swapped out?"**

**Checkpoint:** User confirms the final source list before any fetching happens.

---

## Phase 3 — Persist sources

For each confirmed source **not already in `docs/references/INDEX.md`**:

1. Invoke `/fetch-paper {title or arXiv ID or DOI}` — this downloads the PDF to `docs/papers/{slug}.pdf` and can bootstrap the reference skeleton.
2. Invoke `/references` to run the extraction pipeline and produce the full `docs/references/{slug}.md`, including its `INDEX.md` row.

For sources already indexed, skip straight to using their existing `docs/references/{slug}.md` in Phase 4 — do not re-fetch or re-extract.

If `/fetch-paper` returns `NOT_FOUND` for a source, do not fabricate its content: keep it out of the Review's cited claims and note it under Gaps and open questions in Phase 4 as a source that could not be retrieved.

---

## Phase 4 — Formalization

1. Generate a unique review ID: `YYYY-MM-DD-{topic-slug}` (e.g. `2026-07-14-quality-diversity-curricula`). The slug is 3–5 words in kebab-case describing the reviewed topic.
2. Write the review document to `docs/reviews/{review-id}.md` using the template at `templates/review.md`.
3. Structure the Review section per the comparison axis agreed in Phase 0 (sub-theme / chronology / competing approaches).
4. **Objectivity guardrail:** the entire document is a synthesis of the literature and nothing else. It does not synthesize what this project should do about the topic, and it does not mention this project, any other internal document (a proposal, `docs/project/research.md`, another review, a fix doc), or the design decision/gap that motivated the review. The Background section states why the topic matters *in field terms* (the problem, question, or gap in the literature itself) — never "this is being reviewed to check proposal X" or "this informs decision Y." If the scoping conversation named a specific internal document or decision, that context stays in the conversation and shapes source selection only; it must not appear in `docs/reviews/{review-id}.md`. Recommendations for this project, or explicit comparisons against a specific internal document, belong in a separate proposal or in conversation — never in the review document.
5. Every claim in the Review section must trace to a specific source in the References table — cite inline per `.agents/rules/references.md` style (Author et al., Year). Claims that can't be attributed to a specific source get removed or moved to Gaps and open questions as an explicit open question.
6. The References table must list exactly the sources confirmed in Phase 2 — no additions, no silent drops.

**Announce the file path** to the user after writing: `Review written to docs/reviews/{review-id}.md`.

---

## Phase 5 — Edit mode

Triggered when the user references an existing review by ID, filename, or topic.

1. Read the existing review from `docs/reviews/`.
2. Identify which section(s) the user wants to change.
3. If the edit adds or removes a source, re-run the relevant slice of Phase 2 (relevance check) and Phase 3 (persist) for any new source before editing the Review or References sections.
4. Apply edits using targeted replacements — do not rewrite the whole document.
5. Update the `Status` field if appropriate (`draft → active → superseded`). No other bookkeeping is required.

---

## Naming and indexing

- All reviews live in `docs/reviews/`
- File name: `{YYYY-MM-DD}-{topic-slug}.md`
- Status field values: `draft`, `active`, `superseded`
- When starting a new review, check if a similar one already exists before searching (list `docs/reviews/*.md` and scan titles/scope lines)

---

## Synergy with other skills

| Skill | When to invoke |
|-------|---------------|
| `/fetch-paper` | Phase 3, once per confirmed source not already saved |
| `/references` | Phase 2 (relevance criteria), Phase 3 (extraction pipeline), Phase 5 edits that touch sources |

---

## References

| # | Title | Authors | Year | Venue | Relevance |
|---|-------|---------|------|-------|-----------|
| 1 | Preferred Reporting Items for Systematic Reviews and Meta-Analyses: The PRISMA Statement | Moher, D.; Liberati, A.; Tetzlaff, J.; Altman, D.G. | 2009 | PLOS Medicine 6(7): e1000097. DOI: 10.1371/journal.pmed.1000097 | Establishes the identify-screen-eligibility-include funnel that structures Phases 2–3 (broad candidate pool filtered to a confirmed, criteria-justified source list) |
| 2 | Guidelines for Conducting Systematic Literature Reviews in Software Engineering | Kitchenham, B.; Charters, S. | 2007 | EBSE Technical Report EBSE-2007-01 | Grounds the scoping-before-searching order (define the research question and inclusion/exclusion criteria before the search) that motivates Phase 0 preceding Phase 2 |
