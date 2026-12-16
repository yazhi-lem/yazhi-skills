# How this library is organised

Three rules, all enforceable by `python3 scripts/validate_skills.py` and
`python3 scripts/build_index.py --check`. This file explains *why* they are the rules;
[`skill-authoring`](../skills/tools/skill-authoring/SKILL.md) explains how to follow them.
The external survey behind them is in [`LAYOUT-RESEARCH.md`](LAYOUT-RESEARCH.md).

## 1. Tamil names are identity; everything else is generic

The eight Yazhi pods keep their Tamil names — `anbu-ops`, `arivu-data`, `kanaku-biz`,
`karuppu-sec`, `oviya-design`, `thozhan-dev`, `uyir-sre`, `vajra-assistant`. Those names
are the company's own vocabulary; renaming them to English would erase the thing that
makes this catalogue *Yazhi's*.

The cost of a Tamil name is discoverability, so each pod skill pays it explicitly:

- it must carry a **`**Generic task:**`** line in its body — one plain-English phrase,
  e.g. `onboarding a node or agent, and reconciling task state`;
- that phrase is indexed as `genericTask` in `skills.json` and listed in the
  *Generic handles* table in [`CATEGORIES.md`](../CATEGORIES.md);
- a pod skill without the line is a **validation error**, not a warning.

**Everything else is named generically.** No codename, no product nickname, no Tamil for
a technique skill: `tamil-text-processing`, `secure-code-review`, `change-management`.
The rule is mechanical: if a name is not one of the eight pods, English and
task-describing.

`POD_SKILLS` in `scripts/lib_skills.py` is the allowlist. Adding a ninth pod means
editing that set and writing its generic-task line — a deliberate act, not a drift.

## 2. A skill is one task, not one persona

A skill is atomic when you can answer "what is the one thing this makes me do?" in a
sentence, and the body is **350–850 words**. If the answer needs "and", it is two skills.

The pods are the exception that proves it: their names are personas, but their bodies are
single-task (one workflow, one checklist, one anti-patterns section). A pod name may
describe a *role*; the body still does one job.

**Split, and how it was done:** `secure-code-review` was 1075 words holding two tasks —
finding the defects and *writing the review comments*. The comment-tag taxonomy moved to
`review-finding-tags` (its own workflow, table and anti-patterns); `secure-code-review`
is now 700 words and points at it. The lesson: split on the task boundary you can see in
the headings, not the one you assumed.

**Remaining non-atomic skills** (split queue): `pr-loophole-review` (1000 words) and
`yazhi-org-status` (996 words, a hub that may legitimately stay long — mark it as such
rather than splitting it), plus three `tamil/` skills 50 words over the window
(`tamil-content-writing`, `tamil-localization`, `tamil-transliteration`) that need a trim,
not a split.

## 3. Every skill links out and is linked back

This is the zettelkasten rule. A skill that nothing links to is invisible; a skill that
links nowhere is a dead end.

- **Edges are backticked names** that resolve to a real skill (`tamil-aksharas`, not
  "the akshara skill"). Inline technical terms in backticks are ignored, so `data-testid`
  never becomes a fake link.
- **`## Related` is the explicit link table** — 2–4 siblings with a reason each. Use it
  when the connection is real but has no natural sentence to live in.
- **Backlinks are generated, never hand-written.** `scripts/build_index.py` writes
  [`graph.json`](../graph.json) and [`LINKS.md`](../LINKS.md): hubs, orphans, isolated
  skills, and the full adjacency.
- Current state: 92 skills, 319 resolved links, 0 orphans, 0 isolated. A new skill must be
  linked from at least one existing skill before it counts as added.

## 4. Names are short, kebab-case, and the folder is the ID

1. Kebab-case, `[a-z0-9-]`, at most **4 tokens** (`first-aid-and-emergencies` is the limit).
2. The frontmatter `name` equals the directory name; other skills link to that ID.
3. A domain prefix (`tamil-`, `llm-`, `edge-`) is allowed when the bare name would collide:
   `tamil-localization` vs `data-residency-compliance`.
4. A name may not describe a sentence: `content-quality-review` good,
   `content-quality-review-of-social-media-posts` not.

## 5. Categories are facets, not ownership

`skills/<category>/<name>/` exists because hosts load skills from a two-level tree. The
category answers "which kind of work is this", never "who owns it":

- `repos/` — one per **public** repo. `yazhi-api` is deliberately absent (private repo);
  do not "fix" that.
- `fde/` — customer-facing delivery **and** the eight pods. They share a workflow
  (discovery → build → deploy → operate), so they share a category.
- `tamil/`, `security/`, `ai-ml/`, `sovereign/`, `ops/`, `gtm/`, `tools/` — technique.
- `yazh-life/` — audience, not technique: the ~12-year-old.
- `social-media/`, `computer-use/` — surface where the work happens.

Adding a category is a last resort: it costs a plugin path, an `install.sh -c` value, a
title, and a purpose line. The ecosystem norm is a *flat* `skills/<name>/`; our two-level
tree is a deliberate exception that stays cheap because categories never nest.

## 6. Everyday development is a path, not a catalogue

See [`DEV.md`](../DEV.md): the ~20 skills an agent actually reaches for in a normal
working day, ordered by the order the work happens. The catalogue answers "what exists";
`DEV.md` answers "start where".
