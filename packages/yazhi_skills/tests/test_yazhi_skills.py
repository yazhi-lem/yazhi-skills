"""Tests for yazhi_skills, the multi-language skills library.

These run against the real ``skills/`` tree in the repo, because a library that
only passes against fixtures hides exactly the breakage a repo-wide refactor
causes. Rendition tests write into a temporary copy so they never touch the
checked-in skills.

    python3 -m pytest packages/yazhi_skills/tests -q
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from yazhi_skills import Library, __version__, locale, resolve_locale  # noqa: E402
from yazhi_skills.locales import CANONICAL_LANGUAGE, LOCALES, TRANSLATION_TARGETS  # noqa: E402
from yazhi_skills.localization import (  # noqa: E402
    RenditionStatus,
    render_rendition,
    rendition_status,
    segment,
    sha_of_skill,
    translate_body,
)
from yazhi_skills.translators import GlossaryTranslator  # noqa: E402
from yazhi_skills.validate import script_ratio, validate_library  # noqa: E402

REPO = HERE.parents[2]
SKILLS = REPO / "skills"


# ------------------------------------------------------------------ locales
def test_twelve_locales_with_english_canonical():
    assert len(LOCALES) == 12
    assert CANONICAL_LANGUAGE == "en"
    assert len(TRANSLATION_TARGETS) == 11


@pytest.mark.parametrize("code", ["ta", "ta-IN", "Tamil", "tamil"])
def test_locale_aliases(code):
    assert locale(code).code == "ta"


def test_urdu_is_rtl():
    assert locale("ur").rtl is True
    assert locale("ta").rtl is False


def test_unknown_locale_falls_back_to_english():
    assert resolve_locale("xx").code == "en"


# ------------------------------------------------------------------ library
def test_discovers_the_whole_repo():
    lib = Library.discover(REPO)
    assert len(lib) >= 80, f"expected the full catalogue, found {len(lib)}"
    assert not lib.errors, lib.errors


def test_skill_names_are_unique_and_resolvable():
    lib = Library.discover(REPO)
    names = lib.names()
    assert len(names) == len(set(names))
    assert "tamil-aksharas" in lib


def test_get_unknown_skill_suggests():
    lib = Library.discover(REPO)
    try:
        lib.get("tamil-akshara")  # typo
    except KeyError as exc:
        assert "tamil-aksharas" in str(exc)
    else:
        pytest.fail("expected KeyError")


def test_search_finds_tamil_skill():
    lib = Library.discover(REPO)
    hits = lib.search("akshara")
    assert hits
    assert any("akshara" in s.name for s in hits[:3])


def test_canonical_skill_loads_english_only():
    lib = Library.discover(REPO)
    skill = lib.get("tamil-aksharas")
    assert skill.language == "en"
    assert skill.body_for("ta") == skill.body  # no rendition yet -> English


# ------------------------------------------------------------------ segmentation
def test_segment_keeps_code_fences_intact():
    body = "# Title\n\nIntro text.\n\n```python\nprint('hi')\n```\n\n1. First step\n"
    kinds = [k for k, _ in segment(body)]
    assert "code" in kinds
    assert kinds.count("heading") == 1


def test_translate_body_preserves_structure_with_stub_translator():
    body = "# Heading\n\nSome prose.\n\n| a | b |\n|---|---|\n| 1 | 2 |\n\n1. Do the thing\n"
    translated = translate_body(body, GlossaryTranslator(), "ta")
    assert translated.count("# ") == body.count("# ")
    assert translated.count("|") == body.count("|")
    assert translated.count("1.") == body.count("1.")


def test_protected_tokens_survive_translation():
    """Inline code and skill names must never be translated."""

    def shouty(text: str, language: str) -> str:
        return text.upper()

    body = "See `tamil-aksharas` and run `python3 scripts/x.py`."
    out = translate_body(body, shouty, "hi")
    assert "`tamil-aksharas`" in out
    assert "`python3 scripts/x.py`" in out
    # The prose around them is translated (upper-cased by the stub).
    assert "SEE" in out


# ------------------------------------------------------------------ renditions
def _make_library_copy(tmp_path: Path) -> Path:
    dest = tmp_path / "repo"
    (dest / "skills").mkdir(parents=True)
    src = SKILLS / "tamil" / "tamil-aksharas"
    shutil.copytree(src, dest / "skills" / "tamil" / "tamil-aksharas")
    return dest


def test_rendition_written_and_detected(tmp_path):
    root = _make_library_copy(tmp_path)
    lib = Library.discover(root)
    skill = lib.get("tamil-aksharas")
    text = render_rendition(
        skill,
        "ta",
        translated_description="தமிழ் எழுத்துகள் பற்றிய வழிகாட்டி.",
        translated_body=skill.body,
        generator="test",
        verified=False,
    )
    path = tmp_path / "repo/skills/tamil/tamil-aksharas/locales/ta.md"
    path.parent.mkdir(parents=True)
    path.write_text(text, encoding="utf-8")

    lib2 = Library.discover(root)
    skill2 = lib2.get("tamil-aksharas")
    assert "ta" in skill2.renditions
    assert rendition_status(skill2, "ta") == RenditionStatus.UNVERIFIED
    assert skill2.body_for("ta") == skill.body


def test_verified_gate_refuses_unverified_rendition(tmp_path):
    from yazhi_skills.library import UnverifiedRendition

    root = _make_library_copy(tmp_path)
    lib = Library.discover(root)
    skill = lib.get("tamil-aksharas")
    path = tmp_path / "repo/skills/tamil/tamil-aksharas/locales/ta.md"
    path.parent.mkdir(parents=True)
    path.write_text(
        render_rendition(skill, "ta", "விவரம்.", skill.body, generator="test", verified=False),
        encoding="utf-8",
    )
    with pytest.raises(UnverifiedRendition):
        lib.reload().get("tamil-aksharas", language="ta", require_verified=True)


def test_rendition_becomes_stale_when_source_changes(tmp_path):
    root = _make_library_copy(tmp_path)
    lib = Library.discover(root)
    skill = lib.get("tamil-aksharas")
    path = root / "skills/tamil/tamil-aksharas/locales/ta.md"
    path.parent.mkdir(parents=True)
    path.write_text(
        render_rendition(skill, "ta", "விவரம்.", skill.body, generator="test"), encoding="utf-8"
    )
    assert rendition_status(lib.get("tamil-aksharas"), "ta") != RenditionStatus.STALE

    # Edit the canonical skill: the rendition must now be flagged.
    canonical = root / "skills/tamil/tamil-aksharas/SKILL.md"
    canonical.write_text(canonical.read_text(encoding="utf-8") + "\nExtra line.\n", encoding="utf-8")
    reloaded = Library.discover(root)
    assert rendition_status(reloaded.get("tamil-aksharas"), "ta") == RenditionStatus.STALE


# ------------------------------------------------------------------ validation
def test_canonical_validation_passes_on_repo():
    report = validate_library(Library.discover(REPO))
    assert report.checked_skills >= 80
    assert report.ok, [str(i) for i in report.errors[:10]]


def test_validation_rejects_english_text_in_tamil_rendition(tmp_path):
    root = _make_library_copy(tmp_path)
    skill = Library.discover(root).get("tamil-aksharas")
    path = root / "skills/tamil/tamil-aksharas/locales/ta.md"
    path.parent.mkdir(parents=True)
    # Describes itself as Tamil but carries English prose.
    path.write_text(
        render_rendition(skill, "ta", "This is not Tamil.", skill.body, generator="test"),
        encoding="utf-8",
    )
    report = validate_library(Library.discover(root))
    assert not report.ok
    assert any("not a Tamil rendition" in i.message for i in report.errors)


def test_script_ratio_ignores_digits_and_punctuation():
    assert script_ratio("தமிழ் 2026, 12% — வணக்கம்!", "tamil") == pytest.approx(1.0)


def test_script_ratio_detects_english():
    assert script_ratio("This is English text.", "tamil") < 0.2


# ------------------------------------------------------------------ coverage
def test_coverage_covers_every_locale():
    lib = Library.discover(REPO)
    coverage = lib.coverage()
    assert set(coverage) == set(LOCALES)
    for counts in coverage.values():
        assert sum(counts.values()) == len(lib)


def test_version_is_semver():
    parts = __version__.split(".")
    assert len(parts) == 3
    assert all(p.isdigit() for p in parts)
