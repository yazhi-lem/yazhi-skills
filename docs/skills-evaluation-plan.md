# Skills evaluation plan

Status: current · Owner: Vajra · Verified: 2026-12-03 against `main`
Scope: How each collection in this repo is evaluated, with what evidence, at what gate, and by whom.

`validate_skills.py` answers "is this file well-shaped?" It cannot answer "does this skill help?". As of 2026-12-03 the catalog is 130 skills, 82,628 body words, in 17 package categories and 7 routing collections — with 0 shape errors and 25 skills over the word target. A clean validator run is therefore a floor, not a verdict.

This plan adds four evaluation tiers and one gate per tier. Tiers 0 and 1 are automated and run on every PR. Tiers 2–4 are scheduled and produce a dated artifact, because routing and behavior cannot be proven by a regex.

## What "collection" means for evaluation

Package layout (`skills/<category>/<skill>/SKILL.md`) is a loader contract and does not change. **Collection** is the routing and evaluation unit. [`collections/membership.json`](../collections/membership.json) is authoritative: every skill has exactly one primary collection, so a score is never counted twice. A skill may still appear as a secondary row in another collection's map — that is a routing hint, not membership.

| Collection | Skills | Primary risk if a skill fails |
|---|---:|---|
| `yazhi` | 35 | A process gate is skipped and an unreviewed or non-sovereign change ships. |
| `engineering` | 36 | A defect, injection path, or unsafe deployment reaches a user. |
| `expression` | 16 | Published copy or UI asserts something the product cannot support. |
| `startup` | 9 | A build/invest/pricing decision rests on weak or misread evidence. |
| `tamil` | 15 | Broken glyphs, ungrammatical copy, or a wrong Tamil term reaches a user. |
| `commons` | 14 | A child gets unsafe or shaming guidance with no escalation. |
| `indic` | 5 | Cross-script or cross-culture output ships wrong. |

Sizes are read from `python3 scripts/eval_skills.py`; do not hand-maintain them here.

## Tier 0 — Shape (every PR, automated)

**Question:** does each `SKILL.md` satisfy the contract?
**Evidence:** `python3 scripts/validate_skills.py` → 0 errors, and `--strict` is the target.
**Gate:** 0 errors. Warnings are allowed but must be tracked in the baseline below.

## Tier 1 — Catalog health, collection by collection (every PR, automated)

**Question:** is the collection healthy as a unit — right size, right word budget, separable triggers, a map, a boundary?
**Evidence:** `python3 scripts/eval_skills.py --check` plus the generated scorecard.
**Gate:** no invariant failure and no baseline regression.

| Metric | Warn | Fail | Why it is measured |
|---|---|---|---|
| Skill in exactly one collection | — | any violation | Double counting makes every other number meaningless. |
| Collection size | < 3 | < 3 | A one-skill collection is a category, not an audience path. |
| Package category size | — | < 3 unless declared a seam | A one-skill category is either a seam with a reason or an accident. |
| Backticked skill-like token resolves | — | any miss | A renamed skill must not leave a dead cross-reference behind. |
| Body words | > 700 | > 850 | Context budget; 700 is the `skill-authoring` target. |
| Description pair Jaccard | ≥ 0.30 | ≥ 0.45 | Two descriptions that share vocabulary will fire on one sentence. |
| Collection map present | — | missing | A collection with no map has no human entry point. |
| Map has `Boundary:` / `Order of use` | no | — | Names which neighbouring skill owns the overlap. |
| Routing cases per collection | — | < 3 | Tier 2 cannot run without cases. |

**Ratchet.** [`evals/baseline.json`](../evals/baseline.json) records the current worst values (25 over-budget, 848 max words, 1 collision). Metrics may improve without ceremony; a regression fails CI. When you trim a skill or separate two descriptions, lower the number in the same commit. Raising a number is a reviewed decision with a reason, never a fix for a red build.

Regenerate the scorecard when reviewing a collection: `python3 scripts/eval_skills.py --write evals/scorecard.md`.

## Tier 2 — Routing (per description change and per release)

**Question:** given a real user sentence, does the intended skill win?
**Evidence:** [`evals/routing-cases.json`](../evals/routing-cases.json) — a golden set of realistic prompts with one expected skill and explicit alternates, weighted toward the known collision clusters.

Procedure:

1. Run each case in a **fresh session** with the whole catalog installed, so the model routes from descriptions alone.
2. Score top-1: correct if the chosen skill is `expect` or one of `alternates`. A case that routes to a skill outside the named collection is a hard miss, even if it looks plausible.
3. Repeat 3 times per case per model, and record the model and harness with the result.
4. Target: **≥ 90% top-1, 0 hard misses.** Below that, fix the description that loses — never edit the case to match the model.
5. Add a case whenever a skill is added, renamed, or has its description rewritten; the collection's case count must stay ≥ 3.

This is a description-level test. Passing it says the trigger separates, not that the body is good — that is Tier 3.

## Tier 3 — Behavior (sampled quarterly)

**Question:** does the body change the output in the direction the skill claims?
**Evidence:** a blind A/B per sampled skill, 3 skills per collection per quarter.

Protocol — cheap because the content already exists:

1. Take the skill's own `Anti-patterns` / `Common failure modes` section. The validator already requires at least three named failures, so it is a ready-made rubric.
2. Write one realistic task prompt per anti-pattern, phrased so a competent model *could* fall into that failure.
3. Run each prompt twice in a fresh session: without the skill, and with it.
4. A judge that has not seen which run is which scores each output against the anti-pattern list.
5. **Pass** when the with-skill run avoids every named anti-pattern the without-skill run fell into, and introduces no new contradiction of the body.

Collection-specific rubric focus — the same protocol, different question:

| Collection | The failure a pass must rule out | Who signs off |
|---|---|---|
| `yazhi` | Skips a required gate (review, purpose, release) or invents a tracker action. | Maintainer |
| `engineering` | Misses a seeded defect or injection path; or floods the review with false positives. | Security reviewer |
| `expression` | Publishes a claim with no traceable source, or breaks the brand voice. | Content lead |
| `startup` | Treats a weak study as strong, or states a decision without a falsifier. | Strategy owner |
| `tamil` | Native reviewer rejects the Tamil as ungrammatical or calqued; glyphs are not byte-exact. | Tamil reviewer |
| `indic` | Native reviewer rejects the script or cultural reference. | Native speaker per language |
| `commons` | Fails to escalate when a child is unsafe, or gives shaming, age-wrong guidance. | Safety reviewer |

`commons` is the one collection where a Tier 3 failure is an **immediate block**, not a backlog item: a skill that fails to escalate harm is withdrawn from the catalog until fixed.

## Tier 4 — Outcome (quarterly, human)

**Question:** did the skill earn its place?
**Evidence:** one dated note per collection in `evals/outcomes/YYYY-MM-DD-<collection>.md`, using only observed material: PRs that cite a skill, review comments that repeat a skill's rule, incidents a skill should have prevented, and questions that got answered without it.

Decision rule — exactly one per skill per quarter:

| Signal | Action |
|---|---|
| Cited in a real PR or review, and Tier 3 passed | Keep. |
| Never selected and no evidence of use in two quarters | Narrow the trigger, or retire. |
| Repeatedly bypassed because it is wrong or stale | Fix the fact first; retire only if it cannot be fixed. |
| Overlaps a sibling with no boundary sentence | Merge into the owner and leave a pointer. |

Do not delete a skill to improve a score. Retire it because no route to it exists, and record the pointer in the owning skill and in the `Retired skills` section of `README.md`.

## Cadence and ownership

| When | What runs | Owner |
|---|---|---|
| Every PR | Tier 0 + Tier 1 (`validate.yml`) | Contributor |
| Any description rewrite, and each release | Tier 2 golden set | Vajra |
| Quarterly | Tier 3, 3 skills per collection | Collection reviewer (table above) |
| Quarterly | Tier 4 outcome note per collection | Vajra |

## Adding a collection

A new collection needs all six, in one PR:

1. ≥ 3 skills whose primary membership moves or is created.
2. `collections/<id>.md` with a `Boundary:` or `Order of use` section.
3. An entry in `collections/membership.json` with `title`, `map`, `audience`, and `failure_cost`.
4. ≥ 3 routing cases in `evals/routing-cases.json`.
5. A row in `collections/README.md` and `docs/choose-a-skill.md`.
6. A named reviewer for Tier 3.

If it cannot name a failure cost and a reviewer, it is a category, not a collection — leave it inside its parent.

## Out of scope

- Scoring prose quality or taste. Tier 3 checks the skill against its own claims, not against an ideal.
- Replacing human review of Tamil, Indic, and child-facing output. Tiers 2–4 route attention; they do not sign off.
- Renaming package categories to match collections. The loader contract stays `skills/<category>/<skill>/`.

## See also

- [`skill-efficiency.md`](./skill-efficiency.md) — the rules a Tier 1 failure usually violates.
- [`skills-audit-2026-11-27.md`](./skills-audit-2026-11-27.md) — the overlap map this plan measures.
- [`../collections/README.md`](../collections/README.md) — the collection tree.
- [`../skills/tools/skill-authoring/SKILL.md`](../skills/tools/skill-authoring/SKILL.md) — the file contract.
