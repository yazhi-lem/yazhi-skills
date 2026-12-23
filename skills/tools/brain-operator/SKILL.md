---
name: brain-operator
description: "Use when you need to recall what the workspace already knows before planning, when you learn something worth keeping, or when Tamil copy needs a deterministic check — the Yazhi Brain is a Markdown zettelkasten with hybrid search, a link graph, a Tamil lint and an MCP server. Helps you read cited notes instead of re-deriving facts, and capture once instead of writing the same knowledge into three files."
---

The brain (`<workspace>/Yazhi/brain/bin/brain`) is the workspace's working memory: Markdown notes with a `source:` pointer, indexed for hybrid (BM25 + embedding) search. A note is a pointer; the source file is the fact. Tamil lines in this skill are a draft pending native review.

## Workflow

1. **Open with context, not with search.** `brain context --query "<task>" --budget 2000` returns the notes that matter. `brain search "<term>"` is for one term you already know.
2. **Read the note, then open its source.** `brain get <id>` prints the note and its `source:` line. Never quote a note as current without that file and its `created` / `updated` dates.
3. **Follow the graph before concluding "we never decided this".** `brain backlinks <id>` and `brain neighbors <id>` show the links. `brain orphans` lists notes nobody links.
4. **Capture with a source, and expect a refusal.** `brain capture -t "<title>" -b "<body>" -f permanent --source path#Lx-Ly` is the only write. A near-duplicate is refused and the existing note is named; update that note.
5. **Link, do not re-file.** `brain link <a> <b>` links both ways. `brain suggest <id>` proposes neighbours. The id is the address; moving the file does not keep it.
6. **Keep the graph healthy.** `brain check` reports orphans, broken links, and duplicates. Run it after a batch of captures.
7. **Lint Tamil before a human reads it.** `brain lint draft.md` checks joins, register mixing, glossary terms, and banned words. Glossary terms live in `brain/glossary.yaml`.
8. **Ask, and accept an abstention.** `brain ask` answers from cited notes and exits 1 when the brain does not know. Ingest the missing source. Do not retry the same question in English.
9. **From an agent, prefer MCP.** `brain serve` exposes the same verbs (configured in `.mcp.json`): search, get, capture, context, ask, digest.

## Which verb to reach for

| Situation | Command |
| --- | --- |
| Starting work, unknown state | `context --query … --budget 2000` |
| One known term | `search "<term>"` |
| A claim needs its source | `get <id>` → open `source:` |
| "Did we decide this?" | `backlinks <id>`, `neighbors <id>` |
| Learning something durable | `capture -f permanent --source …` |
| Near-duplicate refusal | update the named note, add a link |
| Copy review (Tamil) | `lint draft.md` |
| Answer with citations | `ask "…"` (exit 1 = abstain) |
| Graph rot | `check`, `orphans` |
| Machine structuring | `index`, reindex-links, `stats` |

## Defaults

- **`--budget 2000`** for planning; 500 before editing one file.
- **`-f permanent`** for anything cited later. One `source:` pointer per note.
- Capture at the end of the session. Offline tests: `python3 -m pytest -q` from the brain directory.

## Anti-patterns

- **Treating a note as the fact.** The note is a dated pointer. Quoting it without the source file is the expensive failure.
- **Capturing without `--source`.** A note with no pointer cannot be audited.
- **Forcing a duplicate through.** A refusal names the note to update. Update it.
- **Hand-editing the index.** Links are engine-owned. Use `brain index` or reindex-links.
- **Editing Tamil copy without `lint`.** Mechanical errors are the linter's job; a native reviewer judges meaning. The Tamil in this skill is still a draft.

## Related

| Skill | Why it is linked |
| --- | --- |
| [`apex-operator`](../apex-operator/SKILL.md) | `apex maintain` runs the brain digest on a timer; `apex brain` passes through |
| [`yazhi-work-status`](../../yazhi-org/yazhi-work-status/SKILL.md) | the cross-repo plan the notes are meant to explain |
| [`tamil-content-writing`](../../tamil/tamil-content-writing/SKILL.md) | the prose the deterministic `lint` is checking |
| [`upstream-monitor`](../upstream-monitor/SKILL.md) | whose digest lands in the brain as dated notes |
