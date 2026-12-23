#!/usr/bin/env python3
"""yazhi-work-start may read local agent counts, never session text."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from lib_skills import load_skill  # noqa: E402

SKILL = (
    Path(__file__).resolve().parents[1]
    / "skills"
    / "yazhi-org"
    / "yazhi-work-start"
    / "SKILL.md"
)


class WorkStartPatternsTest(unittest.TestCase):
    def test_brief_records_counts_and_refuses_session_text(self) -> None:
        skill = load_skill(SKILL)
        self.assertLessEqual(skill.word_count, 700)
        self.assertIn("Pattern (local agents)", skill.body)
        self.assertIn("7-day repos", skill.body)
        self.assertIn("Never open a prompt", skill.body)
        self.assertIn("$CLAUDE_DIR/history.jsonl", skill.body)
        self.assertIn("$PI_DIR/sessions/", skill.body)


if __name__ == "__main__":
    unittest.main()
