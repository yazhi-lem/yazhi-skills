---
name: brain-operator
description: "Use when you need to recall what the workspace already knows before planning, when you learn something worth keeping, or when Tamil copy needs a deterministic check — the Yazhi Brain is a Markdown zettelkasten with hybrid search, a link graph, a Tamil lint and an MCP server. Helps you read cited notes instead of re-deriving facts, and capture once instead of writing the same knowledge into three files."
---

The brain (`~/Yazhi/brain/bin/brain`) is the workspace's working memory: Markdown
notes with a `source:` pointer into the file and line range they came from, indexed
for hybrid (BM25 + embedding) search. A note is a **pointer**; the source file is
the fact. Every session starts by reading it and ends by adding to it.

## Workflow

1. **Open with context, not with search.** `brain context --query "<what I am about
   to do>" --budget 2000` returns a token-budgeted pack of the notes that matter, so
   one call replaces five guesses. Search (`brain search "swaram fertility"`) is for
   a specific term you already know you need.
2. **Read the note, then open its source.** `brain get <id>` prints the note and its
   `source:` line. The note may be stale; the source file is the fact. Never quote a
   note's claim as current without checking the source (and `created`/`updated`).
3. **Follow the graph before concluding "we never decided this".**
   `brain backlinks <id>` and `brain neighbors <id>` show what points at the note and
   what it points to; `brain orphans` lists notes nobody links.
4. **Capture with a source, and expect a refusal.** `brain capture -t "<title>"
   -b "<body>" -f permanent --source path#Lx-Ly` is the only write path. Near-duplicates
   are **refused by design** and the existing note is named — update that note instead
   of adding a second version of the truth.
5. **Link, do not re-file.** `brain link <a> <b>` links both directions; `brain suggest
   <id>` proposes neighbours. Moving a note between folders loses its identity — the
   id is the address.
6. **Keep the graph healthy.** `brain check` reports orphans, broken links and
   duplicates. Run it after a batch of captures, not monthly when the report is unreadable.
7. **Lint Tamil before a human reads it.** `brain lint draft.md` is deterministic —
   புணர்ச்சி joins, register mixing, glossary terms, banned words. `brain glossary`
   terms live in `brain/glossary.yaml`; `brain style` and `brain exemplars` show
   cadence measured from the classical poets.
8. **Ask in Tamil, and accept an abstention.** `brain ask "GPU தடை என்ன?"` answers
   from cited notes and exits 1 with `தெரியவில்லை` when the brain does not know. An
   abstention is the correct answer to an out-of-scope question — treat it as a signal
   to go and ingest the missing source, not to retry in English.
9. **From an agent, prefer the MCP server.** `brain serve` exposes the same verbs over MCP (server
   `yazhi-brain`, configured in `.mcp.json`): `brain_search`, `brain_get`,
   `brain_capture`, `brain_context`, `narathar_ask`, `brain_digest`.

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
| Machine structuring | `index`, `reindex-links`, `stats` |

## Defaults

- **`--budget 2000`** for a planning context pack; 500 for a quick sanity check before
  editing one file.
- **`-f permanent`** for anything cited later; literature notes are for raw ingest.
- **One source pointer per note.** A note with two sources is two notes or a hub.
- **Capture at the end of the session**, not during: it forces you to check whether
  the brain already says it.
- Engine tests are offline and fast: `cd brain && python3 -m pytest -q`.

## Anti-patterns

- **Treating a note as the fact.** The note is a pointer with a date; the source file
  is the truth. Quoting a stale note is the most expensive failure here.
- **Capturing without `--source`.** A note with no pointer cannot be audited and will
  be re-derived rather than checked.
- **Forcing a duplicate through.** `capture` refusing is the feature that keeps one
  version of the truth; the fix is to update the note it names.
- **Hand-editing `indexes/`** or writing notes straight into `permanent/` — the index,
  links and backlinks are engine-owned; use `index` / `reindex-links`.
- **Re-asking `ask` in English after `தெரியவில்லை`.** The abstention means the brain
  lacks the source. Ingest it, or say the brain does not know.
- **Editing Tamil copy without `lint`.** Register mixing and புணர்ச்சி errors are
  mechanical; a native reviewer's time is for judgement, not for spelling.
- **Ignoring `check` output.** An unlinked note is invisible to `context`, the only
  reader that matters.

## Related

| Skill | Why it is linked |
| --- | --- |
| [`apex-operator`](../apex-operator/SKILL.md) | `apex maintain` runs the brain digest on a timer; `apex brain` passes through |
| [`yazhi-org-status`](../../org/yazhi-org-status/SKILL.md) | the cross-repo plan the notes are meant to explain |
| [`tamil-content-writing`](../../tamil/tamil-content-writing/SKILL.md) | the prose the deterministic `lint` is checking |
| [`upstream-monitor`](../upstream-monitor/SKILL.md) | whose digest lands in the brain as dated notes |
