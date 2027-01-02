# Map and read order — yazhi-skills

Status: current · Verified: 2027-01-02 against `main`

## Read order

1. [`YAZHI.md`](../../YAZHI.md) — identity, ownership and final goals.
2. [`.yazhi/README.md`](../README.md) — index of `.yazhi/dev/` fragments and skills.
3. [`README.md`](../../README.md) — install, catalog and contribution workflow.
4. [`CONTRIBUTING.md`](../../CONTRIBUTING.md) — adding/changing a skill and validation gate.
5. [`docs/README.md`](../../docs/README.md) — current doc index and rules.
6. [`skills/tools/skill-authoring/SKILL.md`](../../skills/tools/skill-authoring/SKILL.md) — the `SKILL.md` contract.

## Repo map

| Path | Owns |
|---|---|
| `skills/<category>/<name>/SKILL.md` | The skill catalogue, grouped by category |
| `collections/` | Human-facing collections; `membership.json` is the data source |
| `scripts/` | `build_index.py`, `validate_skills.py`, `eval_skills.py`, `build_skill_bundle.py`, `lib_skills.py` |
| `evals/` | Routing golden set, ratchet baseline, generated scorecard |
| `packages/` | Python harness and skills library packages |
| `dist/` | Committed `.skill` bundles (generated) |
| `.claude-plugin/`, `.codex-plugin/`, `.cursor-plugin/`, `.agents/` | Host manifests for one skills tree |
| `extensions/yazhi/` | Yazhi Pi extension and safety gates |
| `skills.json` | Generated catalogue index (do not hand-edit) |
| `docs/` | Structure, evaluation, certification, style, host guides |
| `install.sh`, `profiles.json`, `certifications.json` | Installer and registries |

## Cross-repo

- Consumes: nothing at runtime; the catalogue is data and Python tooling.
- Produced for: `adhan`, `capitol`, `illakiya`, `open-sangam`, `yazh-unity`, `yazhi-api`, `yazhi-dev` and any agent host that installs `yazhi-skills`.
- Shared skills: this repository owns the portable catalogue; consumers link and never copy.
