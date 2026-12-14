"""Exercise profiles through the installer and the generated index."""

import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from lib_skills import REPO_ROOT


class ProfileTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(dir=REPO_ROOT)
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.dest = self.root / "skills & tools"

    def install(self, *args, root=REPO_ROOT):
        return subprocess.run(
            [root / "install.sh", "--dest", self.dest, *args],
            cwd=self.root, capture_output=True, text=True,
        )

    def test_portable_matches_catalog_and_list(self):
        excluded = {"yazhi-code", "yazhi-org", "yazhi-purpose", "yazhi-growth"}
        index = json.loads((REPO_ROOT / "skills.json").read_text(encoding="utf-8"))
        expected = {
            f"{s['category']}/{s['name']}" for s in index["skills"]
            if s["category"] not in excluded
        }
        plan = self.install("--dry-run", "--profile", "portable")
        self.assertEqual(plan.returncode, 0, plan.stderr)
        self.assertFalse(self.dest.exists())
        actual = [
            line.split()[2] for line in plan.stdout.splitlines()
            if line.startswith("would ")
        ]
        self.assertCountEqual(actual, expected)
        self.assertIn(f"{len(expected)} skill(s) would be installed", plan.stdout)
        self.assertIn({"id": "portable", "count": len(expected)}, index["profiles"])
        listing = self.install("--list")
        self.assertEqual(listing.returncode, 0, listing.stderr)
        self.assertIn(f"portable ({len(expected)} skills)", listing.stdout)

    def write_profiles(self, profiles):
        shutil.copy(REPO_ROOT / "install.sh", self.root)
        (self.root / "scripts").mkdir()
        for script in ("lib_skills.py", "profiles.py"):
            shutil.copy(REPO_ROOT / "scripts" / script, self.root / "scripts")
        (self.root / "skills").symlink_to(REPO_ROOT / "skills")
        (self.root / "profiles.json").write_text(
            json.dumps(profiles), encoding="utf-8"
        )

    def test_excluding_every_category_does_not_install_everything(self):
        categories = [p.name for p in (REPO_ROOT / "skills").iterdir() if p.is_dir()]
        self.write_profiles({"empty": {"excludeCategories": categories}})
        result = self.install("--dry-run", "--profile", "empty", root=self.root)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("dry run: 0 skill(s)", result.stdout)

    def test_unknown_category_fails_before_install(self):
        self.write_profiles({"broken": {"excludeCategories": ["typo"]}})
        result = self.install("--profile", "broken", root=self.root)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("typo", result.stderr)
        self.assertIn("tamil", result.stderr)
        self.assertIn("yazhi-org", result.stderr)
        self.assertFalse(self.dest.exists())

    def test_unknown_profile_fails_before_install(self):
        result = self.install("--profile", "missing")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing", result.stderr)
        self.assertIn("portable", result.stderr)
        self.assertFalse(self.dest.exists())
