# Skills organization plan

Status: current · Owner: Vajra · Verified: 2026-12-03 against `main`
Scope: The six-phase programme that turns 130 skills in 17 categories and 7 collections into a catalog that is routed, budgeted, balanced, and evidenced. Evaluation rules live in [`skills-evaluation-plan.md`](./skills-evaluation-plan.md); this file is the sequence and the exit criteria.

## Where we started (opening baseline, 2026-12-03)

These are the numbers the programme was planned against. For current values run `python3 scripts/eval_skills.py`; do not update this table.

| Fact | Value | Source |
|---|---|---|
| Skills | 130 | `python3 scripts/eval_skills.py` |
| Body words | 82,628 (mean 636) | same |
| Over the 700-word target | 25 (max 848) | same |
| Package categories | 17, three of them with 1–2 skills | `skills/` |
| Routing collections | 7 | `collections/membership.json` |
| Description collisions ≥ 0.30 | 1 | `eval_skills.py` |
| Package categories below 3 skills | 3 | `skills/` |
| Behavior evidence | none | — |
| Outcome evidence | none | — |

The catalog is not broken; it is unmeasured in three of four tiers and unbalanced in size. Each phase below removes one class of doubt and ends in a number, not an opinion.

## Phase 1 — Make collections real

**Goal:** a collection is data and a gate, not a paragraph.
**Work:** `collections/membership.json` as the authoritative partition; `tamil/` promoted to its own collection; `skills.json` carries `collection`; `scripts/eval_skills.py` with a ratchet baseline; `evals/routing-cases.json`; CI runs `--check`.
**Exit:** `eval_skills.py --check` green, 130/130 skills in exactly one collection, every collection has a map and ≥ 3 routing cases.
**Gate:** fails on any membership violation, thin collection, missing map, or baseline regression.
**Status:** done in this change.

## Phase 2 — Bring every skill inside the word budget

**Goal:** 25 over-budget skills → 0, without losing procedure.
**Work:** one PR per 4–5 skills, longest first (`pr-loophole-review` 848, `skill-authoring` 845, `yazhi-daily-rhythm` 843, `tamil-text-processing` 843, `tamil-content-writing` 837). For each: move lookup tables and long examples into the owning sibling skill, keep the workflow and anti-patterns, then lower `evals/baseline.json` in the same commit.
**Exit:** `over_budget: 0`, `words_max ≤ 700`, baseline lowered to 0/700.
**Gate:** the ratchet makes any new over-budget skill fail CI immediately; once the count is zero, `validate_skills.py --strict` joins CI and word warnings become errors.
**Result (2026-12-03):** all 25 trimmed in one pass, 82,628 → 80,472 body words (mean 636 → 619, max 848 → 700). Baseline lowered to 0/700, `--strict` now runs in CI and is green. Where the material was reference rather than procedure it moved to the owning sibling or was cut: `tamil-text-processing` dropped a letter-class table `tamil-aksharas` already owns, `skill-authoring` folded an 11-row checklist into the 5 rows the validator cannot judge, and six skills lost anti-pattern bullets that restated a sibling's boundary.

## Phase 3 — Separate the remaining triggers

**Goal:** routing proven, not assumed.
**Work:** run the 38-case golden set per [`skills-evaluation-plan.md`](./skills-evaluation-plan.md) Tier 2; record model, harness, and score in `evals/routing-runs/YYYY-MM-DD.md`. Fix the descriptions that lose. Resolve the one live collision (`indic-transliteration` ↔ `tamil-transliteration`) by naming the language scope in each description. Add cases for the clusters the 2026-11-27 audit listed as still colliding.
**Exit:** ≥ 90% top-1 across the set, 0 hard misses, `collisions: 0`, every collection ≥ 3 cases.
**Gate:** Tier 2 must be re-run and re-recorded on every description rewrite.
**Result so far (2026-12-03):** the static half is done — `collisions: 0`, every collection has ≥ 3 cases, and the validator now fails on any backticked token that looks like a skill but matches no directory (it previously only checked lines containing "see" or "per", which is how `yazhi-daily-rhythm` cited a non-existent `org-impactful-change` for a week). The model-run half is **open**: it needs fresh sessions per the Tier 2 procedure, and its result must be recorded in `evals/routing-runs/` before the phase can be called complete.

## Phase 4 — Balance the collections and the categories

**Goal:** size stops predicting attention.
**Work:** two separate decisions, both documented.
*Collections:* `yazhi` (35) and `engineering` (36) hold 55% of the catalog; `indic` (5) and `startup` (9) are thin. Either split the two large ones along an existing seam (`engineering` → `engineering` + `security`/`fde`) or record why 36 is the right size. Fill the gap the audit named: `commons` has 14 child-facing skills and nothing for an ordinary adult user, and `design` has exactly one skill.
*Categories:* `design` (1), `agentic` (2), and `yazhi-purpose` (2) are below the 3-skill floor. Merge each into a neighbour or justify it as a deliberate seam in `CATEGORY_TITLES`.
**Exit:** no collection above 30% of the catalog without a written reason; no category below 3 skills without a written reason; `commons` and `design` gaps either filled or explicitly declined.
**Gate:** `MIN_COLLECTION_SIZE` stays 3; add a category-size check to `eval_skills.py`.

**Decisions (2026-12-03):**

| Question | Decision | Reason |
|---|---|---|
| Split `yazhi` (35) or `engineering` (36)? | No | Each is 27–28% of the catalog, inside the 30% line. Splitting `engineering` by sub-domain would force a developer to choose a collection before knowing their task; the routing cases already separate security, FDE, and AI/ML inside it. |
| `indic` (5) and `startup` (9)? | Keep | Both pass the floor of 3. `indic/` is a declared seam collection that grows one language at a time; its own rule says a new language earns a collection at 8 skills. |
| `design` (1), `agentic` (2), `yazhi-purpose` (2)? | Keep, with reasons in code | Merging would rename directories, invalidate bundles, and blur an identity the collection layer already routes. Each is recorded in `SEAM_CATEGORIES` in `scripts/eval_skills.py`, and the scorecard prints the reason. |
| `commons` adult-user gap | Declined for now | The gap is real, but filling it is new content, not organisation. Recorded here so it is not rediscovered as a defect; a future `adult-life` collection is the shape to add. |
| Category-size check | Added | `eval_skills.py --check` now fails on any category below 3 skills that is not a declared seam. |

## Phase 5 — Behavior evidence for every collection

**Goal:** the body demonstrably beats the model's default.
**Work:** run the Tier 3 A/B protocol (anti-patterns as the rubric) for 3 skills per collection; publish `evals/behavior/YYYY-MM-DD-<collection>.md` with the prompt, both outputs, the blind verdict, and the reviewer. `commons` first — a skill that fails to escalate harm is withdrawn immediately.
**Exit:** 7 dated behavior notes, ≥ 2 of 3 sampled skills passing per collection, `commons` at 3/3.
**Gate:** a `commons` failure blocks release; other failures become Phase 2 or Phase 6 work, not a silent backlog.

## Phase 6 — Outcome review and retirement

**Goal:** every skill earns its place, or leaves with a pointer.
**Work:** one dated outcome note per collection in `evals/outcomes/`, using only observed material — PRs citing a skill, review comments repeating a rule, incidents a skill should have prevented, questions answered without it. Apply the keep / narrow / fix / retire rule from the evaluation plan.
**Exit:** 7 outcome notes; a keep/narrow/retire decision for all 130 skills; retirements recorded in `README.md` and pointed to from the owning skill; catalog count either stable or smaller with reasons.
**Gate:** no skill is deleted for a score. Retirement requires "no route to it exists", not "it is long".

## Sequencing

```
Phase 1 ──► Phase 2 ──► Phase 3 ──► Phase 5 ──► Phase 6
                └────► Phase 4 ──┘
```

Phase 2 and Phase 4 are independent and can run in parallel. Phase 3 needs Phase 2 finished for the skills it touches, because trimming a body rarely changes its trigger. Phase 5 needs Phase 3, since a skill that never routes cannot be sampled honestly. Phase 6 needs Phase 5 evidence.

## Definition of done for the programme

1. `eval_skills.py --check` and `validate_skills.py --strict` both green on `main`.
2. 0 skills over 700 words; 0 description collisions ≥ 0.30.
3. Routing ≥ 90% with 0 hard misses, recorded per model.
4. 7 behavior notes and 7 outcome notes, each dated with a named reviewer.
5. Every collection has a map, a boundary sentence, and a reviewer.
6. The catalog's size is a decision with a reason, not a residue.

## What this programme will not do

- Rename package categories to match collections. The loader contract is `skills/<category>/<skill>/SKILL.md` and stays.
- Delete skills to make a number smaller. Phase 6 retires on evidence of no route, not on length.
- Replace human review of Tamil, Indic, and child-facing output. The phases route attention; they do not sign off.
