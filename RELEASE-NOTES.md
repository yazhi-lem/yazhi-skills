# Release notes

## 1.0.0 — 2026-12-09

First versioned release. 143 skills, 19 categories, 7 routing collections.

**The catalog**

- Every skill belongs to exactly one collection (`collections/membership.json`), so no score is counted twice.
- A 45-case routing golden set (`evals/routing-cases.json`) checks that descriptions separate; `scripts/eval_skills.py` gates collection health on every PR.
- `scripts/route.py` ranks skills for a task sentence offline and scores itself against the golden set: 35/45 in position one, 40/45 inside the top five, no model involved.
- `certifications.json` records a content hash per verified skill, so editing one invalidates its claim.

**Packaging**

One `skills/` tree, one manifest per host: `.claude-plugin/`, `.codex-plugin/`, `.cursor-plugin/`, `.devin-plugin/`, `.kimi-plugin/`, `.muse-plugin/`, `.antigravity-plugin/`, `.hermes-plugin/`, `.agents/plugins/`. Same version everywhere; nothing is copied.

**Install**

- Claude Code: `/plugin marketplace add yazhi-lem/yazhi-skills`
- Pi: `./install.sh --pi`
- Portable subset: 101 of the 143 skills are generic; four categories encode a specific company's operating model and are excluded from the command in the README.
