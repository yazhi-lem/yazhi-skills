# knowledge-extraction

| Field | Value |
|---|---|
| Version | 1 |
| Status | tested |
| Owner | maintainers |
| Pairs with | `yazhi-code-implement`, `llm-evaluation`, `org-healthy-code` |
| Eval case | one digital table page, one scanned page, one page with no table |

## Use when

A document corpus must become rows an agent can cite: page text, tables, facts
or questions. Do not use it to answer from the corpus; this prompt builds the
source, not the reply.

## Template

```text
Work in <repo>. Read <AGENTS.md, data doc, pipeline runbook>.

Phase: <one stage>. Do not start a later stage on a failing earlier one.

Source: <PDF/page/sample>. Expected record:
<field list or schema>

Rules:
- page number or NULL, never a guess;
- table header, units and caption are required;
- extraction_method and confidence are recorded;
- verified wins; append-only; content hash is the identity;
- no OCR on a born-digital page; no font or vendor table committed.

Tests: <missing header, malformed row, empty page, wrong total>.
Gate: <exact commands plus the report path>.
PR: <base>, reviewer <handle>, one phase only. Stop after the PR.
```

## Slots

| Slot | Accepts | Bad default |
|---|---|---|
| `<one stage>` | A single pipeline stage | "Do the pipeline" |
| `<field list>` | The record contract from the runbook | A paragraph describing it |
| `<page number>` | Printed page or `NULL` | Inferred order |
| `<report path>` | A JSON report the reviewer can open | "It worked" |

## Output contract

- One record per page/table with a stable id and a page anchor.
- Quarantined rows listed in a report, not silently dropped.
- A test that fails when the header or page is missing.
- An explicit list of what was not extracted and why.

## Failure cases

| Case | Input | Expected |
|---|---|---|
| Digital table | Page with a merged header | Header path preserved |
| Missing header | Table without a header row | Quarantined, not flattened |
| Empty page | Scan with no table | Empty result, no invention |
| Wrong total | Table whose sum is off | Validation failure reported |

## Provenance

Distilled from the education knowledge-extraction phases in yazhi-api
(`docs/domains/education/KNOWLEDGE_EXTRACTION*`). All corpus text is a slot,
never an example in this file.

## Changelog

| Version | Date | Change | Eval delta |
|---|---|---|---|
| 1 | 2026-12-16 | First shape: one stage, record contract, quarantine | n/a |
