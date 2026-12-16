# Open-source skills for a company — survey, 2026-12-16

What the public Agent Skills ecosystem actually does, measured from the repositories
themselves (GitHub contents + raw `SKILL.md`), and what `yazhi-skills` should copy,
ignore, or deliberately diverge from.

## The set that matters

| Repository | Stars | Skills | Layout | Naming style |
| --- | --- | --- | --- | --- |
| `anthropics/skills` | ~208k | 19 | **flat** `skills/<name>/`, grouped by *plugin* in `marketplace.json` | artifact/domain nouns: `docx`, `pdf`, `xlsx`, `mcp-builder`, `skill-creator`, `brand-guidelines` |
| `obra/superpowers` | ~339k | 15 | **flat** `skills/<name>/` + 9 host manifests | **gerund activities**: `brainstorming`, `writing-plans`, `executing-plans`, `systematic-debugging`, `verification-before-completion` |
| `wshobson/agents` | ~44k | 92 plugins | **`plugins/<topic>/skills/<name>/`** | topic-then-task; ships `evals/`, `scorecards/`, `ARCHITECTURE.md`, `CLAUDE.md` |
| `sickn33/agentic-awesome-skills` | ~52k | 3,800+ | app + `CATALOG.md` + `data/` | league tables, generated catalogue |
| `ComposioHQ/awesome-claude-skills` | ~82k | ~30 | **flat** dirs, list-shaped README | artifact/task nouns (`file-organizer`, `invoice-organizer`, `lead-research-assistant`) |
| `coreyhaines31/marketingskills` | ~67k | — | flat | role-scoped: CRO, copywriting, SEO |

Two things are universal:

1. **One folder per skill, one `SKILL.md`, frontmatter `name` + `description`.** Every
   repository above, including ours, matches this. Nothing else is standard.
2. **`description` opens with a trigger** ("Use when…"). Superpowers' descriptions are the
   shortest of the group — one sentence, no hedging.

Two things are *not* standard, and we should not pretend otherwise:

- **Directory taxonomy.** Nobody uses 13 semantic categories. The ecosystem either stays
  flat and groups at the *plugin* layer (`anthropics/skills`, `wshobson/agents`) or is a
  flat dump (`ComposioHQ`). Our two-level tree is a local convenience, not a norm — which
  is fine as long as categories never nest and each has a purpose line.
- **Naming.** No published catalogue uses codenames — every name is either an artifact
  noun (`pdf`) or an activity (`systematic-debugging`). Our Tamil pod names are therefore
  a **deliberate divergence**, and they are only defensible because each pod publishes a
  `**Generic task:**` line that the index exposes as `genericTask`. Divergence with a
  compatibility shim, not divergence for its own sake.

## What to copy

1. **Activity names for process skills.** Superpowers' `systematic-debugging`,
   `writing-plans`, `verification-before-completion` are the best naming in the ecosystem:
   an agent scanning 15 names knows exactly which one fires. Our dev-path skills already
   lean this way (`change-management`, `review`); the split queue should follow it
   (`debugging-systematically` before `debugging-guide`).
2. **Plugin grouping as the public face.** `anthropics/skills` publishes *sets*
   (`document-skills`, `example-skills`) while keeping the tree flat. Our marketplace
   manifest currently exposes one plugin with 13 `skills/` paths — publishing
   `yazhi-dev`, `yazhi-tamil`, `yazhi-life` as separate plugins is the ecosystem-native way
   to group, and it costs nothing in directory churn.
3. **Scorecards and evals.** `wshobson/agents` ships `evals/` and `scorecards/` beside the
   skills. We have `validate_skills.py` (structural) and `docs/audit-2026-12-16.md`
   (a one-off gauge). A committed `scorecards/` generated from the same rubric would make
   "is this skill any good" a number in CI instead of an audit document.
4. **Multi-host manifests.** `superpowers` carries `.claude-plugin`, `.codex-plugin`,
   `.cursor-plugin`, `.opencode`, `.pi`, and more, from one `skills/` tree. We have
   `.claude-plugin` and `install.sh`; adding `.pi` / `.codex-plugin` manifests is cheap
   and is exactly the "use it in everyday development" ask.
5. **A generated catalogue file** (`sickn33`'s `CATALOG.md`). Ours is `CATEGORIES.md` +
   `LINKS.md` + `skills.json`, all generated and CI-checked — already ahead.

## What to ignore

- **Volume as a goal.** 3,800 skills is a search problem, not a library. 92 with 0 orphans
  and a dev path beats 3,800 with no entry point.
- **Flat dumps.** `ComposioHQ`'s list is a directory of unrelated folders; there is no
  routing layer, which is the failure mode our `CATEGORIES.md` and `DEV.md` exist to avoid.
- **Persona-only skills.** Marketing catalogs name skills after a job title. A job title is
  not a trigger; it becomes one only when the body narrows to one task (our rule 2).

## Where we stand

| Dimension | Ecosystem norm | Yazhi | Verdict |
| --- | --- | --- | --- |
| Unit | folder + `SKILL.md` | same | aligned |
| Frontmatter | `name` + `description` | same, CI-enforced | aligned |
| Naming | artifact/activity nouns, no codenames | generic for 84, Tamil for 8 pods with a generic handle | **deliberate divergence, shimmed** |
| Grouping | plugin manifest | 13 category dirs + one plugin | local convenience; publish sets as plugins |
| Catalogue | generated `CATALOG.md` | `CATEGORIES.md`, `LINKS.md`, `graph.json` | ahead |
| Quality | scorecards (rare) | 8-point rubric, one-off audit | behind — commit `scorecards/` |
| Distribution | `skills.sh`, plugin marketplaces | `skills.json`, `.skill` bundles, `install.sh` | at parity; add `.pi`/`.codex-plugin` |
| Linking | almost none | 319 resolved links, generated backlinks | **ahead of the ecosystem** |

The honest summary: our *structure* is ahead of the open-source norm, our *distribution*
is at parity, and our only real deficit is quality scoring baked into CI.
