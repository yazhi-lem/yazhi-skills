# Prompt library

Status: current · Owner: maintainers · Verified: 2026-12-16 against `main`
Scope: reusable, versioned prompt templates for Yazhi agents and engineers.
Skills live in `skills/`; prompts live here and are referenced by the skill that
owns their trigger.

A prompt template is not a saved chat message. It is the reusable shape of a
behaviour that has been run against named cases, with slots, an output
contract, and a failure path. The prompt-generation skill
[`prompt-engineering`](../../skills/ai-ml/prompt-engineering/SKILL.md) owns
when to use one and how to version it.

## Index

| Id | Template | Use when | Pairs with | Status |
|---|---|---|---|---|
| `pr-execution` | [`pr-execution.md`](pr-execution.md) | An agent must change a repo in one reviewable slice | `yazhi-git-pr`, `org-impactful-change`, `yazhi-code-implement` | tested |
| `code-review` | [`code-review.md`](code-review.md) | A reviewer must judge a diff against named invariants | `secure-code-review`, `org-healthy-code` | tested |
| `knowledge-extraction` | [`knowledge-extraction.md`](knowledge-extraction.md) | A document corpus must become citable rows | `yazhi-code-implement`, `llm-evaluation` | tested |
| `tamil-answer-or-refusal` | [`tamil-answer-or-refusal.md`](tamil-answer-or-refusal.md) | A grounded answer must cite a source or refuse in Tamil | `tamil-content-writing`, `harness-language-contract` | draft |

## File shape

Every prompt follows [`_template.md`](_template.md). The required parts are:

1. **Metadata** — id, version, status, owner, paired skill, eval case.
2. **Template** — one fenced block with named slots in angle brackets.
3. **Slots** — a table naming each slot, what it accepts, and the bad default.
4. **Output contract** — what a correct result contains, and what a refusal
   looks like.
5. **Failure cases** — the cases the prompt was tested against, including one
   malformed or out-of-scope case.
6. **Provenance and changelog** — where the sample came from, what changed.

## Rules

- **Tamil first, no silent English fallback.** A Tamil request gets a Tamil
  answer or a Tamil refusal. Technical identifiers stay in English. Tamil
  copy in this library is a draft until a native speaker signs it off.
- **Redact before storing.** No names, phone numbers, tokens, customer text or
  corpus fragments. The prompt carries the shape; the eval fixture carries the
  cases.
- **Source or refuse.** A factual answer names its page, row or URL; otherwise
  the output contract says refuse.
- **Version, never overwrite.** `v1`, `v2` and a one-line changelog. A
  regression needs a baseline.
- **Do not add a skill for a prompt.** A prompt is data here; the owning skill
  is the trigger. If a prompt needs a new trigger, update the skill that owns
  it instead of creating a second one.

## Adding a prompt

```bash
cp library/prompts/_template.md library/prompts/<id>.md
# fill the slots, add the index row above, run the skill gate
python3 scripts/validate_skills.py --strict
```

The library is not indexed by `skills.json`; the index above is the list a
reader and an agent use.
