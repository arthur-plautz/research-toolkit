---
name: critique
description: Adversarially reviews a project document to surface shallow, fragile, or wrong statements before a real reviewer does. Spawns a read-only opus subagent that verifies load-bearing claims against ground truth (code, installed libraries, cited papers) instead of trusting the document. Handles proposals (docs/proposals/) and literature reviews (docs/reviews/) with different rubrics. Invoke with `/critique`, or when the user asks to critique, stress-test, or find weaknesses in a proposal or review.
---

## Purpose

Get a document torn apart by a hostile-but-fair expert reviewer while it can still
be fixed. The value is not opinion — it is **verification**: load-bearing technical
and grounding claims are checked against ground truth (the actual code, the installed
library source, the cited paper), not accepted on the document's word. That is what
catches the confidently-stated premise that turns out false.

This skill orchestrates; the `document-critic` opus subagent does the review. The
skill never edits the document — critique only. To act on the findings, the user
routes to `/proposals edit` or `/literature-review edit`.

## When to invoke

- User asks to critique, review, stress-test, or find weaknesses in a document
- User invokes `/critique` or `/critique <path-or-id>`
- Before finalizing a proposal or literature review

Not for: interviewing the user about an unwritten plan (that is `/grilling`), or for
applying fixes (that is the `edit` mode of `/proposals` or `/literature-review`).

## Flow

1. **Resolve the target.** Take the path or ID from the user's argument. If none was
   given, use the document in recent conversation context; if still ambiguous, `Glob
   docs/proposals/*.md` and `docs/reviews/*.md` and ask which one.

2. **Detect the type** from the path:
   - under `docs/proposals/` → `proposal`
   - under `docs/reviews/` → `literature-review`
   - anything else → `generic`

3. **Spawn the `document-critic` agent** (subagent_type `document-critic`), passing
   the absolute document path and the detected type. Run it and wait for its result —
   the user is waiting on the critique, so do not proceed without it. The agent is
   read-only; it reads the doc, the project docs it stands on, the code / installed
   libraries its technical claims depend on, and the cited papers, then reports
   findings ordered by severity.

4. **Relay the findings** to the user. The agent's report is not shown to the user
   directly — surface it: lead with the single highest-priority fix, then the
   severity-ordered findings with their evidence, then what held up. Do not water it
   down and do not pad it.

5. **Stop there.** Do not edit the document. If the user wants findings applied,
   point them at `/proposals edit <id>` or `/literature-review edit <id>`.

## Notes

- The rubrics (proposal vs. literature-review vs. generic) live in the
  `document-critic` agent definition, keyed by the type passed in step 3.
- Spawn one agent per document. For several documents, spawn several — do not ask one
  agent to review a batch, so each critique stays focused and its verification deep.
