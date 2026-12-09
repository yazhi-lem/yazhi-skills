#!/usr/bin/env python3
"""Regression tests for `lib_skills.parse_frontmatter`.

The parser is hand-rolled and dependency-free, which means nothing stops it from
drifting away from what a real YAML reader accepts. That drift is silent and
expensive: `validate_skills.py --strict` passes, CI is green, and every agent
loader that does use a YAML reader skips the skill. `yazhi-ops` shipped that way
in #26 -- its description contained `rhythm as a system: four loops`, which YAML
reads as a nested mapping.

These tests pin the parser to the strict side of that disagreement. Run:

    python3 -m unittest discover -s scripts -t scripts -p "test_*.py"

CI runs them on every push and pull request. If PyYAML happens to be installed
(`pip install pyyaml`), the corpus test also cross-checks every SKILL.md against
a real YAML reader; that part is skipped when PyYAML is absent so the repo stays
dependency-free.
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from lib_skills import (  # noqa: E402
    SKILLS_ROOT,
    ParseError,
    parse_frontmatter,
)

try:  # pragma: no cover - optional cross-check
    import yaml
except ImportError:  # pragma: no cover
    yaml = None


def block(body: str) -> str:
    return f"---\n{body}\n---\n\nBody text.\n"


class ParseValidFrontmatter(unittest.TestCase):
    def test_plain_values(self) -> None:
        fields = parse_frontmatter(
            block("name: api-design\ndescription: Use when designing an API.")
        )
        self.assertEqual(fields["name"], "api-design")
        self.assertEqual(fields["description"], "Use when designing an API.")

    def test_wrapped_value_joins_with_a_space(self) -> None:
        fields = parse_frontmatter(
            block("description: Use when wrapping\na long sentence onto two lines.")
        )
        self.assertEqual(
            fields["description"], "Use when wrapping a long sentence onto two lines."
        )

    def test_double_quoted_value_is_unquoted(self) -> None:
        fields = parse_frontmatter(
            block('description: "Use when it reads as a system: four loops."')
        )
        self.assertEqual(fields["description"], "Use when it reads as a system: four loops.")

    def test_single_quoted_value_is_unquoted(self) -> None:
        fields = parse_frontmatter(
            block("description: 'Use when it reads as a system: four loops.'")
        )
        self.assertEqual(fields["description"], "Use when it reads as a system: four loops.")

    def test_backticks_and_dashes_inside_a_plain_value(self) -> None:
        fields = parse_frontmatter(
            block("description: Use when a `kebab-token` follows an — em dash.")
        )
        self.assertEqual(
            fields["description"], "Use when a `kebab-token` follows an — em dash."
        )


class RejectUnparseableFrontmatter(unittest.TestCase):
    """Each case is something a strict YAML reader cannot read as a flat pair."""

    def assert_rejected(self, body: str, needle: str) -> None:
        with self.assertRaises(ParseError) as caught:
            parse_frontmatter(block(body))
        self.assertIn(needle, str(caught.exception))

    def test_colon_space_in_a_plain_value(self) -> None:
        # The yazhi-ops regression, verbatim in shape.
        self.assert_rejected(
            "description: Helps you run the rhythm as a system: four loops.",
            "nested mapping",
        )

    def test_colon_created_by_wrapping_is_rejected(self) -> None:
        self.assert_rejected(
            "description: Use when it reads as a system:\nfour loops.", "mapping"
        )

    def test_trailing_colon_in_a_plain_value(self) -> None:
        self.assert_rejected("description: Use when it ends with colon:", "ends with ':'")

    def test_colon_before_a_tab(self) -> None:
        # Escape written out so the file stays grep-friendly: ":" then a tab.
        self.assert_rejected("description: Use when" + ":\t" + "tabbed", "mapping key")

    def test_comment_hash_in_a_plain_value(self) -> None:
        self.assert_rejected("description: Use when # hashes appear.", "YAML comment")

    def test_tab_in_a_plain_value(self) -> None:
        self.assert_rejected("description: Use when\ttabs appear.", "plain style")

    def test_leading_yaml_indicator(self) -> None:
        for indicator in "-[]{}&*!|>%@`#,?":
            with self.subTest(indicator=indicator):
                self.assert_rejected(
                    f"description: {indicator}starts with an indicator", "YAML indicator"
                )

    def test_unclosed_quote(self) -> None:
        self.assert_rejected('description: "Use when unclosed.', "does not close")

    def test_text_after_the_closing_quote(self) -> None:
        self.assert_rejected('description: "Use when" and more.', "does not close")

    def test_quoted_value_cannot_wrap(self) -> None:
        self.assert_rejected(
            'description: "Use when wrapping\na quoted value."', "one line"
        )

    def test_quoted_value_cannot_continue_on_the_next_line(self) -> None:
        self.assert_rejected('description: "Use when quoted" and this line.', "one line")

    def test_duplicate_key(self) -> None:
        self.assert_rejected("name: a\nname: b", "duplicate frontmatter key")

    def test_empty_value(self) -> None:
        self.assert_rejected("name: api-design\ndescription:", "empty value")

    def test_missing_frontmatter_marker(self) -> None:
        with self.assertRaises(ParseError):
            parse_frontmatter("name: api-design\n---\n")

    def test_unclosed_frontmatter(self) -> None:
        with self.assertRaises(ParseError):
            parse_frontmatter("---\nname: api-design\n")


class CorpusFrontmatter(unittest.TestCase):
    def test_every_skill_parses_strictly(self) -> None:
        paths = sorted(SKILLS_ROOT.glob("*/*/SKILL.md"))
        self.assertGreater(len(paths), 100)
        for path in paths:
            with self.subTest(skill=path.parent.name):
                fields = parse_frontmatter(path.read_text(encoding="utf-8"))
                self.assertEqual(fields["name"], path.parent.name)

    @unittest.skipIf(yaml is None, "PyYAML not installed; run `pip install pyyaml`")
    def test_parser_agrees_with_yaml_on_the_corpus(self) -> None:
        for path in sorted(SKILLS_ROOT.glob("*/*/SKILL.md")):
            with self.subTest(skill=path.parent.name):
                text = path.read_text(encoding="utf-8")
                ours = parse_frontmatter(text)
                theirs = yaml.safe_load(text.split("---", 2)[1])
                self.assertEqual(ours, theirs, f"{path} parses differently in YAML")


if __name__ == "__main__":
    unittest.main()
