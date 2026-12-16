---
name: golden-prompt-samples
description: Use when a prompt worked once and needs to become a reusable, evaluated template for an agent task, or when an agent keeps rediscovering the same instructions. Helps you capture the sample, distil it into slots, and ship it as a versioned artifact instead of a chat message that disappears.
---

A golden prompt sample earned its place: it ran on real inputs, was graded, and is kept as the reference for one behaviour. It is not a clever paragraph saved after one successful chat. The sample is evidence; the template is its reusable form; the eval keeps both honest.

Yazhi adds two constraints: the sample must work in the caller's language (Tamil first, no silent English fallback), and it must be safe for a child or institute deployment — no secrets, corpus dumps or unsourced answers, and a refusal in the same language.

## Workflow

1. **Name one behaviour and its trigger.** Write "when X, the agent does Y" in a single sentence. If it needs "and", it is two samples.
2. **Collect 6–12 real cases, not invented ones.** Pull from logs, tickets or eval runs. Stratify across the typical case, one hard case, one missing-context case, one refusal case, and the language mix (Tamil, English, Tanglish).
3. **Redact before storing.** Remove names, phone numbers, tokens, customer text and corpus fragments. A golden sample that cannot be shown to a reviewer is not golden.
4. **Grade every case against a rubric.** Record the expected output contract for each: citation present, refusal wording, JSON keys, or page number. Keep only cases whose failure would matter.
5. **Distil into a template with named slots.** Role, context, task, constraints, output contract, stop conditions, and 2 examples. Leave no slot implied.
6. **Version it.** `name.v1`, `name.v2`; one line in a changelog saying what changed and which eval case moved. Never edit a live sample in place.
7. **Wire it to the eval.** The template is not done until `llm-evaluation` runs it and a failure is visible. A prompt change without a re-run is an opinion.
8. **Publish the shape, not the data.** Template and rubric live in the skill; redacted cases live in the eval fixture.

## Template classes

| Template | Use when | Required slots |
|---|---|---|
| Execution | An agent must change a repo in one reviewable slice | repo, read-order, one task, out-of-scope, failure tests, gate commands, reviewer, stop |
| Review | A reviewer must judge a diff against named invariants | invariants, evidence required, severity scale, output format |
| Extraction | Text must become rows (facts, tables, citations) | source delimiter, record schema, null rule, validation rule |
| Refusal | The corpus or consent does not support an answer | caller language, refusal sentence, alternative, exit condition |
| Judge | An eval needs a scored verdict | rubric, scale, evidence quote, tie rule |

The execution template, compressed:

```text
Work in <repo>. Read <3 docs>. Task: <one slice>. Branch from <base>.
Do not <out-of-scope>. Tests: <failure cases>. Gate: <commands>.
Open a PR to <base>, reviewer <handle>. Stop after <artifact>.
```

## Yazhi native rules

- Write the trigger in the language the user will use. Keep identifiers, paths and commands in English.
- Process Tamil at grapheme-cluster level; never split on bytes or UTF-16 units.
- Every factual output names its source page or row; otherwise the template's output contract says "refuse".
- The refusal is a complete sentence in the caller's language, not an English apology plus a Tamil fragment.
- A sample that requires a model weight, a commercial font or a vendor mapping table is not portable; record it as a gap.

## Anti-patterns

- **Promoting one lucky output.** One good run proves the model can do it once, not that the prompt will. Collect and grade first.
- **A template with no output contract.** The model cannot fail correctly if "done" is prose. Add keys, citations or a refusal line.
- **An English-only sample for a Tamil task.** It silently trains the fallback the ecosystem forbids; include the Tamil case in the sample set.
- **Storing real user text as the example.** It leaks PII into a public skill and makes the sample unreviewable; redact it.
- **Overwriting `v1` in place.** A regression then has no baseline; keep the old version and add a changelog line.

See `prompt-engineering` for structure and versioning, `llm-evaluation` for the grading loop, `tamil-content-writing` for register, and `skill-authoring` before publishing this as a skill.
