# YAZHI.md — yazhi-skills

Status: current · Owner: yazhi-skills federal lead (Linear) · Verified: 2027-01-02 against `main`
Scope: The portable shared Agent Skills catalogue powering Yazhi across Claude Code, Pi, Codex, Cursor and any skills host. This file is the standard identity file; the harness lives in `AGENTS.md`, the detail in `.yazhi/` and `docs/`. This file links, never restates.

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
| Contributors | Pulavars, agents and community contributors | Small focused PRs under `AGENTS.md` |
| Shared workflow | [`yazhi-skills`](https://github.com/yazhi-lem/yazhi-skills) maintainers | Portable skills; link, never copy |
| Consumers / producers | every Yazhi repo and agent host (consumer); skill contract producer | Contract merge order via `org-cross-repo-change` |

## Contribution

Follow the read order below, then the **Clean focused PR contract** in `AGENTS.md`: one outcome per PR, one branch/worktree from `origin/main`, typical ≤300 changed lines (split at ~400), evidence command + result in the PR body, named-owner review within 48 hours, honest gaps.

Use the shared [`yazhi-skills`](https://github.com/yazhi-lem/yazhi-skills) workflow by name: `yazhi-code-orient`, `yazhi-code-frame`, `yazhi-code-design`, `yazhi-code-implement`, `yazhi-code-test`, `yazhi-code-standards`, `yazhi-git`, `yazhi-git-commit`, `yazhi-git-pr`, `yazhi-code-handoff`, `org-healthy-code`, `org-impactful-change`, `org-cross-repo-change`, `yazhi-review`, `tamil-review`, `secure-code-review`. Link them; do not copy their text into this repo.

Follow `CONTRIBUTING.md`: one skill directory per task, `name` matching directory, description starts "Use when...", one primary collection in `collections/membership.json`, generic skill text (no local paths or internal names), regenerate `skills.json`/manifests/`dist/` and never hand-edit them; skill-contract changes affect every consumer repo, so use `org-cross-repo-change`.

## Final goals

1. Provide one portable, validated, evaluated and certified skills catalogue that every Yazhi repo and supported agent host can install.
2. Keep each skill atomic with a clear trigger and evidence, and keep workflow text out of consuming repos (link, do not copy).
3. Keep counts and claims read from disk (`skills.json`), generated artefacts current, and contribution routed through `skill-authoring`.

## Read order

1. [`YAZHI.md`](./YAZHI.md) (this file) — identity, ownership and structure.
2. [`AGENTS.md`](./AGENTS.md) — harness, catalogue rules, validation gate and clean focused PR contract.
3. [`.yazhi/README.md`](./.yazhi/README.md) — repo-specific agent map.
4. [`.yazhi/STRUCTURE.md`](./.yazhi/STRUCTURE.md) — the `.yazhi/` layout standard.
5. [`docs/README.md`](./docs/README.md) — doc index; catalogue installation lives in [`README.md`](./README.md).
6. [`CONTRIBUTING.md`](./CONTRIBUTING.md) and [`skills/tools/skill-authoring/SKILL.md`](./skills/tools/skill-authoring/SKILL.md) — contribution workflow and SKILL.md contract.

## Structure (`.yazhi/` layout)

| Path | Owns |
|---|---|
| `YAZHI.md` | This identity file: vision, mission, ownership, contribution, final goals, structure |
| `AGENTS.md` | Harness summary: read order, hard rules, repo map, gate, clean focused PR contract |
| `CLAUDE.md` | One line: `@AGENTS.md` |
| `.pi/skills -> ../.yazhi/skills` | Pi project discovery symlink (committed) |
| `.yazhi/README.md` | This repo's internal agent map and doc table |
| `.yazhi/STRUCTURE.md` | The `.yazhi/` layout standard, skill contract and harness |
| `.yazhi/skills/README.md` | Skill index, reading order and maintenance rules |
| `.yazhi/skills/<name>/SKILL.md` | One repo-specific procedure per directory (when present) |
| `docs/README.md` | Current doc index; retired plans live in `archives/` |
| `README.md` | Product overview, install and quick start |

## Skills

This repository owns the shared portable catalogue at `skills/<category>/<name>/SKILL.md`. Repo-local `.yazhi/skills/<name>/SKILL.md` files are reserved for procedures specific to maintaining the catalogue itself (none yet); the contract is in `.yazhi/STRUCTURE.md` §3 and `skills/tools/skill-authoring/SKILL.md`.

## Cross-repo

- Consumes: nothing at runtime; the catalogue is data and Python tooling.
- Produced for: `adhan`, `capitol`, `illakiya`, `open-sangam`, `yazh-unity`, `yazhi-api`, `yazhi-dev` and any agent host that installs `yazhi-skills`.
- Shared skills: this repository owns the portable catalogue; consumers link and never copy.

## Rules for this file

- `Status` / `Verified` lines are the freshness contract; update them on every PR that changes an invariant, a store, or a gate.
- Specific beats generic: name the real module, test, and command.
- No secrets, prompts, corpus text, or personal data. Link details; do not restate `AGENTS.md`.
