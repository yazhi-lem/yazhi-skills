---
name: review-finding-tags
description: Use when you are writing the comments of a code or security review rather than finding the defects — a review that must block merge, a long review a reader needs to sort, or a finding you suspect will be argued with. Helps you tag each finding so a reader can sort a 20-comment review without reading it, and so nothing blocks merge silently.
---

A review is read by someone in a hurry. The finding that mattered is worthless if it
sits fourth inside a paragraph of nits. Tagging makes severity machine-sortable and
merge impact explicit; the tag is the first word after the comment marker.

## Workflow

1. **Read the whole diff before writing one comment.** Commenting as you scroll
   produces a review where the third comment contradicts the first.
2. **Classify every finding into exactly one tag** using the table below. If a finding
   needs two tags, it is two comments.
3. **Write the BLOCKs first**, each followed immediately by its **JUSTIFICATION**
   carrying evidence: `file:line`, the failing test name, or the request that bypasses
   the control. A BLOCK without a JUSTIFICATION is not actionable and will be ignored.
4. **Set the review state to match the tags.** Any BLOCK means `CHANGES_REQUESTED`.
   A formal `APPROVED` next to a "blocked by" comment is a contradiction; do not
   approve "so we can merge and fix later" unless the author accepts the risk in
   writing and the repository allows it.
5. **Re-tag when the author answers.** A QUESTION whose answer reveals a defect becomes
   a BLOCK. A SUGGESTION the author adopts is just deleted, not thanked in a thread.
6. **Leave the merge gate visible.** The review body ends with the count:
   `1 BLOCK, 2 SUGGESTION, 3 NIT` — the author should not have to count.

## Tags and merge effect

| Tag | When to use | Merge effect |
|---|---|---|
| **BLOCK** | A defect that must be fixed first: auth bypass, injection, data loss, a test the PR claims passes but does not, a missing migration, a committed secret | Blocks merge |
| **JUSTIFICATION** | Required immediately after every BLOCK: impact, evidence, why the code is unsafe | — |
| **SUGGESTION** | Improvement the author may take; the change is correct without it | Non-blocking |
| **NIT** | Cosmetic or naming preference | Non-blocking |
| **QUESTION** | You cannot decide until the author explains intent or behaviour | Non-blocking until answered |
| **PRAISE** | Something done well and worth keeping | Non-blocking |
| **FOLLOW-UP** | Real work out of scope for this PR, with a linked issue | Non-blocking |

## Format

```
**BLOCK** — the legal tool raises instead of degrading when the embedder is missing.
**JUSTIFICATION** — `agents/suggested_prompts_test.py::test_every_tool_returns_stub_data[nyaya]`
is red on this head: `embed_query()` raises `EmbeddingUnavailableError`, and
`search_act_sections` catches only `RetrieverError`. The user sees a tool error
instead of the guard's refusal.
**FIX** — make the lazy failure a `RetrieverError`, or catch it in the tool.

**NIT** — `_turn_allowed` could be named `_turn_allowed_sections` for clarity.
```

## Defaults

- **One issue per comment.** Never bury a BLOCK inside a paragraph of nits.
- **BLOCKs first**, then QUESTIONS, then SUGGESTIONs, then NITs, then PRAISE.
- **JUSTIFICATION carries evidence, not opinion.** "This feels unsafe" is not a
  justification; a failing test or a concrete bypassing request is.
- **FOLLOW-UP needs a link.** If no issue exists, create one before commenting.
- **Quote the line you mean.** `file:line` beats "around the auth bit".
- **Nothing is a BLOCK without a reason a non-author can verify** in under a minute.

## Anti-patterns

- **Approving with an open BLOCK.** The green check is what the next reader trusts; a
  contradicting comment is how a bypass ships.
- **Tag inflation.** Marking a style disagreement BLOCK teaches the author to ignore
  the tags entirely.
- **Vague JUSTIFICATION.** "This could be a problem" forces the author to guess what
  you saw; state the input, the sink, and the consequence.
- **Burying the one that matters.** A review that opens with two nits reads as two
  nits, whatever comes after.
- **FOLLOW-UP without an issue** — the work evaporates with the PR thread.
- **Thanking in-thread.** Once a finding is fixed, resolve it; a "thanks" thread hides
  the still-open BLOCK below it.

Use `secure-code-review` to find the findings this skill tags, `threat-modeling` when
the finding is architectural, and `pr-loophole-review` when the suspicion is that a
control was worked around rather than missed.

## Related

| Skill | Why it is linked |
| --- | --- |
| [`secure-code-review`](../secure-code-review/SKILL.md) | the pass that produces these findings |
| [`pr-loophole-review`](../pr-loophole-review/SKILL.md) | when the finding is a deliberate bypass, not a defect |
| [`change-management`](../../ops/change-management/SKILL.md) | the approval path a BLOCK is holding up |
