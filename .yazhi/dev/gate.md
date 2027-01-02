# Gate — yazhi-skills

Status: current · Verified: 2027-01-02 against `main`

Run `./check.sh` from the repo root for the unified local gate (same interface across Yazhi repos: `--quick`, `--only id,id`, `--skip id,id`, `--list-gates`, `--help`; logs in `.check/logs/`). Raw commands below.

Regenerate generated files after a skill change, then run every check from `.github/workflows/validate.yml`:

```bash
python3 scripts/build_index.py
python3 scripts/build_skill_bundle.py --per-skill

python3 scripts/build_index.py --check
python3 scripts/build_skill_bundle.py --per-skill --check
python3 scripts/validate_skills.py --strict
python3 scripts/eval_skills.py --check
python3 -m unittest discover -s scripts -t scripts -p "test_*.py"
python3 -m pytest -q packages/harness/tests
python3 -m pytest -q packages/yazhi_skills/tests
python3 -m json.tool .claude-plugin/plugin.json > /dev/null
python3 -m json.tool .claude-plugin/marketplace.json > /dev/null
python3 -m json.tool skills.json > /dev/null
bash -n install.sh
```

When changing a skill contract that other repos reference, follow `org-cross-repo-change` and split the catalogue change from consumer updates.
