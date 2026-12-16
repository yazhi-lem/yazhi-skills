"""Translator adapters: anything that turns ``text`` into another language.

Two ship here, and their difference matters:

* ``HttpTranslator`` calls an OpenAI-compatible endpoint. This is how real
  renditions are produced locally (llama-server, vLLM, Ollama) with no data
  leaving the machine — deliberate, because skill text describes proprietary
  internal practice.
* ``GlossaryTranslator`` is a deterministic, *structural* translator used by
  tests and by a dry run. It does not pretend to translate prose; it swaps a
  small glossary and marks the remainder, so the pipeline can be exercised
  without claiming quality it does not have.
"""

from __future__ import annotations

import json
import os
import re
import time
import urllib.error
import urllib.request
from typing import Dict, Optional

from .locales import locale

SYSTEM_PROMPT = (
    "You are a professional technical translator for software engineering "
    "documentation. Translate the user's text into {language} ({native}). "
    "Rules: preserve inline code, file paths, and identifiers exactly as given; "
    "keep the meaning precise and the register instructional; output only the "
    "translation with no commentary or preamble."
)


class TranslationError(RuntimeError):
    pass


class HttpTranslator:
    """Calls an OpenAI-compatible ``/chat/completions`` endpoint."""

    def __init__(
        self,
        model: str,
        base_url: str = "http://127.0.0.1:11434/v1",
        *,
        api_key: Optional[str] = None,
        api_key_env: str = "YAZHI_TRANSLATE_API_KEY",
        temperature: float = 0.0,
        timeout: float = 120.0,
        max_tokens: int = 1024,
        retries: int = 2,
    ) -> None:
        self.model = model
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key or os.environ.get(api_key_env, "")
        self.temperature = temperature
        self.timeout = timeout
        self.max_tokens = max_tokens
        self.retries = retries

    @property
    def name(self) -> str:
        return f"http:{self.model}"

    def __call__(self, text: str, language: str) -> str:
        loc = locale(language)
        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT.format(language=loc.english, native=loc.native),
                },
                {"role": "user", "content": text},
            ],
            "temperature": self.temperature,
            "max_tokens": self.max_tokens,
        }
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        last_error: Optional[Exception] = None
        for attempt in range(self.retries + 1):
            request = urllib.request.Request(
                f"{self.base_url}/chat/completions",
                data=body,
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            if self.api_key:
                request.add_header("Authorization", f"Bearer {self.api_key}")
            try:
                with urllib.request.urlopen(request, timeout=self.timeout) as response:
                    data = json.loads(response.read().decode("utf-8"))
                choice = data["choices"][0]["message"]
                content = (choice.get("content") or "").strip()
                if not content and choice.get("reasoning_content"):
                    raise TranslationError(
                        "model returned only reasoning; increase max_tokens or disable thinking"
                    )
                if not content:
                    raise TranslationError("empty translation returned")
                return content
            except (urllib.error.URLError, TimeoutError, KeyError, json.JSONDecodeError) as exc:
                last_error = exc
                if attempt < self.retries:
                    time.sleep(1.5 * (attempt + 1))
        raise TranslationError(f"translation failed after {self.retries + 1} attempts: {last_error}")


#: A deliberately tiny glossary — enough to prove the pipeline end to end and to
#: keep a dry run visibly marked as not-a-translation. It is NOT a translation
#: system and must never be used to publish a rendition.
_GLOSSARY: Dict[str, Dict[str, str]] = {
    "ta": {"skill": "திறன்", "workflow": "செயல்முறை", "step": "படி", "table": "அட்டவணை"},
    "hi": {"skill": "कौशल", "workflow": "कार्यप्रवाह", "step": "चरण", "table": "तालिका"},
    "kn": {"skill": "ಕೌಶಲ", "workflow": "ಕಾರ್ಯಹರಿವು", "step": "ಹಂತ", "table": "ಕೋಷ್ಟಕ"},
    "ml": {"skill": "നൈപുണ്യം", "workflow": "പ്രവാഹം", "step": "ഘട്ടം", "table": "പട്ടിക"},
    "te": {"skill": "నైపుణ్యం", "workflow": "ప్రవాహం", "step": "దశ", "table": "పట్టిక"},
    "bn": {"skill": "দক্ষতা", "workflow": "কর্মপ্রবাহ", "step": "ধাপ", "table": "সারণি"},
    "gu": {"skill": "કૌશલ્ય", "workflow": "કાર્યપ્રવાહ", "step": "પગલું", "table": "કોષ્ટક"},
    "mr": {"skill": "कौशल्य", "workflow": "कार्यप्रवाह", "step": "पायरी", "table": "तक्ता"},
    "or": {"skill": "ଦକ୍ଷତା", "workflow": "କାର୍ଯ୍ୟପ୍ରବାହ", "step": "ପର୍ଯ୍ୟାୟ", "table": "ସାରଣୀ"},
    "pa": {"skill": "ਹੁਨਰ", "workflow": "ਕਾਰਜਪ੍ਰਵਾਹ", "step": "ਕਦਮ", "table": "ਸਾਰਣੀ"},
    "ur": {"skill": "مہارت", "workflow": "کام کا بہاؤ", "step": "مرحلہ", "table": "جدول"},
}


class GlossaryTranslator:
    """Structural stand-in: glosses known terms and marks the rest.

    Output is tagged so nobody mistakes it for a real rendition — validation
    flags it, and ``generator`` records ``glossary-dry-run``.
    """

    name = "glossary-dry-run"

    def __call__(self, text: str, language: str) -> str:
        loc = locale(language)
        glossary = _GLOSSARY.get(loc.code, {})

        def swap(match: re.Match) -> str:
            word = match.group(0)
            return glossary.get(word.lower(), word)

        translated = re.sub(r"\b[A-Za-z]+\b", swap, text)
        marker = f"[{loc.native} · dry-run]"
        return f"{marker} {translated}"


def translator_from_spec(spec: Optional[str], *, model: Optional[str] = None, base_url: Optional[str] = None):
    """Build a translator from a CLI spec string.

    ``dry-run`` -> GlossaryTranslator; anything else is treated as a model name
    for ``HttpTranslator``.
    """
    if not spec or spec == "dry-run":
        return GlossaryTranslator()
    return HttpTranslator(spec, base_url or "http://127.0.0.1:11434/v1", max_tokens=2048)
