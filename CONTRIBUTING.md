# Contributing

Thanks for contributing to yazhi-skills. The detailed skill-writing guide is
[`skills/tools/skill-authoring/SKILL.md`](skills/tools/skill-authoring/SKILL.md) —
read it before writing or reviewing a skill; it covers the frontmatter
contract, the body quality bar, and where a skill file belongs.

## Adding or changing a skill

1. Add or edit `skills/<category>/<skill-name>/SKILL.md`. The directory name
   and the frontmatter `name` must match, and the `description` starts with
   "Use when...".
2. Add a row for the skill to the catalog in [`README.md`](README.md).
3. Give the skill exactly one primary collection in
   [`collections/membership.json`](collections/membership.json). Secondary
   mentions in collection maps are routing hints, not membership.
4. A new category also needs a title in `CATEGORY_TITLES` in
   [`scripts/lib_skills.py`](scripts/lib_skills.py).
5. If the skill is the first of its kind, add a routing case to
   [`evals/routing-cases.json`](evals/routing-cases.json) too.

Skills are generic by default: no absolute or local paths, internal repo
names, employee names, or tracker internals — use `<repo>`, `<workspace>`,
`<org>`, and Plane. `validate_skills.py` fails on violations.

## Validate before opening a pull request

Run the full build and check:

```bash
python3 scripts/build_index.py
python3 scripts/build_skill_bundle.py --per-skill
python3 scripts/validate_skills.py
python3 scripts/eval_skills.py --check
```

Commit the regenerated `skills.json`, `.claude-plugin/plugin.json`, and
`dist/` alongside your change — CI fails if any of them is stale. Do not
hand-edit those generated files; regenerate them with the commands above.

### Run the tests

Run the three test suites checked by CI from the repository root. The two
pytest suites need pytest installed (`python3 -m pip install pytest`).

```bash
python3 -m unittest discover -s scripts -t scripts -p "test_*.py"
python3 -m pytest -q packages/harness/tests
python3 -m pytest -q packages/yazhi_skills/tests
```
