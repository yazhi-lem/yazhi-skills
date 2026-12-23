#!/usr/bin/env python3
"""The prompt library is data, not a skill, so validate_skills.py does not see it.

These checks pin the file shape that prompt-engineering points at: every
template has the sections in library/prompts/_template.md, the index names
each file, and Tamil copy stays marked as a draft.
"""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIBRARY = ROOT / "library" / "prompts"
REQUIRED = (
    "## Use when",
    "## Template",
    "## Slots",
    "## Output contract",
    "## Failure cases",
    "## Provenance",
    "## Changelog",
)


class PromptLibraryTest(unittest.TestCase):
    def test_every_template_has_the_required_sections(self) -> None:
        templates = sorted(
            p for p in LIBRARY.glob("*.md") if p.name not in {"README.md", "_template.md"}
        )
        self.assertGreaterEqual(len(templates), 4)
        index = (LIBRARY / "README.md").read_text(encoding="utf-8")
        for path in templates:
            text = path.read_text(encoding="utf-8")
            self.assertTrue(text.startswith(f"# {path.stem}\n"), path.name)
            for heading in REQUIRED:
                self.assertIn(heading, text, f"{path.name} missing {heading}")
            self.assertIn(f"`{path.stem}`", index, f"index missing {path.stem}")

    def test_tamil_template_stays_a_draft(self) -> None:
        text = (LIBRARY / "tamil-answer-or-refusal.md").read_text(encoding="utf-8")
        self.assertIn("Draft — native review pending", text)
        self.assertIn("| Status | draft |", text)

    def test_prompt_engineering_points_at_the_library(self) -> None:
        skill = (
            ROOT / "skills" / "ai-ml" / "prompt-engineering" / "SKILL.md"
        ).read_text(encoding="utf-8")
        self.assertIn("library/prompts/", skill)


if __name__ == "__main__":
    unittest.main()
