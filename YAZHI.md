# YAZHI.md — yazhi-skills

Status: current · Owner: yazhi-skills federal lead (Linear) · Verified: 2027-01-02 against `main`
Scope: The portable shared Agent Skills catalogue powering Yazhi across Claude Code, Pi, Codex, Cursor and any skills host. This file is the identity and entry point; details are fragmented under `.yazhi/dev/` and linked from there.

## Vision

One portable, validated skills library that lets every Yazhi agent and repository work the same way — sovereign, cited, Tamil-native and honest.

## Mission

- Own the shared workflow skills (orient, frame, design, implement, test, handoff, review, org and language gates) as one catalogue.
- Keep every skill atomic, validated, evaluated and certified, with generated indexes and bundles committed from scripts.
- Publish the catalogue for every Yazhi repo to consume by reference, never by copying text into repos.

## Ownership

| Role | Who / where | Owns |
|---|---|---|
| Federal lead | yazhi-skills maintainer named in Linear | Product outcome, priorities, final goal, scope-change approval |
| Repo owner / reviewer | Skill authoring reviewers and native Tamil reviewers | Harness, CI gates, security-sensitive and contract review |
| Contributors | Pulavars, agents and community contributors | Small focused PRs under `.yazhi/dev/pr-contract.md` |
| Shared workflow | [`yazhi-skills`](https://github.com/yazhi-lem/yazhi-skills) maintainers | Portable skills; link, never copy |
| Consumers / producers | every Yazhi repo and agent host (consumer); skill contract producer | Contract merge order via `org-cross-repo-change` |

## Contribution

Chain: `AGENTS.md` → `YAZHI.md` → [`.yazhi/README.md`](./.yazhi/README.md) → `.yazhi/dev/`. Do not restate the rules here; follow the fragment that owns the question:

- [`.yazhi/dev/pr-contract.md`](./.yazhi/dev/pr-contract.md) — clean focused PR contract (shared pattern)
- [`.yazhi/dev/skills.md`](./.yazhi/dev/skills.md) — shared `yazhi-skills` workflow (shared pattern)
- [`.yazhi/dev/rules.md`](./.yazhi/dev/rules.md) — repo-specific hard rules
- [`.yazhi/dev/gate.md`](./.yazhi/dev/gate.md) — exact commands and proof
- [`.yazhi/dev/map.md`](./.yazhi/dev/map.md) — repo map, read order and cross-repo contracts
- [`.yazhi/dev/languages.md`](./.yazhi/dev/languages.md) — language policy: C, Rust, Blood (optional) (shared pattern)
- [`.yazhi/dev/autonomy.md`](./.yazhi/dev/autonomy.md) — atomic autonomous growth rules (shared pattern)

Repo-specific rules and commands live in [`.yazhi/dev/rules.md`](./.yazhi/dev/rules.md) and [`.yazhi/dev/gate.md`](./.yazhi/dev/gate.md).

## Final goals

1. Provide one portable, validated, evaluated and certified skills catalogue that every Yazhi repo and supported agent host can install.
2. Keep each skill atomic with a clear trigger and evidence, and keep workflow text out of consuming repos (link, do not copy).
3. Keep counts and claims read from disk (`skills.json`), generated artefacts current, and contribution routed through `skill-authoring`.

## `.yazhi`

Entry map: [`.yazhi/README.md`](./.yazhi/README.md) · layout standard: [`.yazhi/dev/standard.md`](./.yazhi/dev/standard.md). This repo owns the shared portable catalogue at `skills/<category>/<name>/SKILL.md`; repo-local `.yazhi/skills/` is reserved for catalogue-maintenance procedures (none yet).

## Rules for this file

- `Status` / `Verified` lines are the freshness contract; update them on every PR that changes an invariant, a store, or a gate.
- Vision, ownership and final goals are owned by the federal lead; changes need their review.
- No secrets, prompts, corpus text, or personal data.
