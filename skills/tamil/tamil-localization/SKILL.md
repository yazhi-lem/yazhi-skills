---
name: tamil-localization
description: Use when adapting a UI, product, or app for Tamil-speaking users — translating interface strings, laying out text, choosing fonts, or formatting dates/numbers. Helps you avoid the layout breakage, font-rendering failures, and grammatically broken output that literal string-substitution localization causes for Tamil.
---

Localizing into Tamil is not find-and-replace: Tamil is agglutinative, verb-final, expands versus English, and needs a font that shapes conjuncts and reorders vowel signs. Dropping it into fixed-width buttons, concatenated templates, or Latin-only fonts produces clipped text, tofu, and ungrammatical sentences.

## Workflow

1. **Budget 30-60% more space than the English source.** Tamil words and conjuncts render wider than the Latin equivalent, and short labels expand disproportionately ("Save Changes" → "மாற்றங்களை சேமிக்கவும்"). Size fixed-width buttons and nav items with that margin, or use auto-sizing containers.
2. **Verify the font shapes Tamil correctly.** Confirm a Tamil OpenType table with GSUB/GPOS rules for conjuncts and vowel-sign reordering: in க + ி → கி the sign appears *left* of the consonant despite being encoded after it. Fonts without Tamil support render tofu; older device defaults are the usual culprit.
3. **Never build sentences by concatenating translated word fragments around a variable.** `"{name} உள்நுழைந்தார்"` breaks when name-dependent case/honorific markers or word order need to shift; use full sentence templates with placeholders positioned per Tamil grammar, and get separate templates for pluralization/gender/honorific variants rather than trying to reuse one skeleton.
4. **Respect SOV order and postpositions, not English's SVO + prepositions.** "Click here to continue" is not word-for-word "இங்கே கிளிக் தொடர" — Tamil localizers write the verb last and restructure clause order; a literal calque reads as broken or comically formal/wrong.
5. **Format dates, numbers, and currency per the ta-IN locale**, not by translating English format strings. Use `Intl.DateTimeFormat('ta-IN')` / `Intl.NumberFormat('ta-IN')` rather than hardcoding patterns — Indian digit grouping (10,00,000, not 1,000,000) and DD/MM/YYYY differ from US conventions even with Western digits.
6. **Test truncation and line-wrap with real translated strings**, not lorem-ipsum placeholders — string-processing bugs from `tamil-text-processing` (cutting mid-grapheme-cluster) surface exactly here, in ellipsis/truncation logic applied to translated labels.
7. **Have a native reviewer check register and naturalness** before shipping — see `tamil-content-writing` for what "natural" means concretely.

## Key considerations at a glance

| Concern | English default | Tamil requirement |
|---|---|---|
| String length | Baseline | +30-60% expansion |
| Word order | SVO | SOV, verb-final |
| Grammar | Isolating | Agglutinative (case, plural, tense suffixes stack) |
| Font | Any Latin font | Tamil OpenType shaping (GSUB/GPOS) |
| Numbers | 1,000,000 | 10,00,000 (lakh/crore) |
| Dates | MM/DD/YYYY | DD/MM/YYYY, Tamil month names in formal text |
| Plurals | Singular/plural suffix | Often unmarked on nouns; no English-style plural template |

## Glyph behaviors a Tamil font must shape correctly

Test all five geometries with the specific font file — a font can pass four and still break the fifth:

| Behavior | Marks | Example (base க) | What failure looks like |
|---|---|---|---|
| Right-side vowel sign | ா ி ீ | கா, கி, கீ | sign detached or overlapping |
| Ligated/below sign (shape varies per consonant) | ு ூ | கு vs டு vs று | generic hook instead of the consonant-specific ligature |
| Left-side reordered sign | ெ ே ை | கெ (encoded க+ெ) | sign renders *after* the consonant |
| Two-part split sign | ொ ோ ௌ | கொ (one code point, two pieces) | only one half renders, or halves misplaced |
| Pulli and conjuncts | ், க்ஷ, ஸ்ரீ | க், க்ஷ, ஸ்ரீ | dot missing/floating; conjunct renders as separate letters |

The complete sign inventory with code points is in `tamil-swaram-vowels`; the full 247-letter grid for coverage testing is in `tamil-aksharas`.

## Anti-patterns / common failure modes

- **Fixed-width UI elements sized only for English text length** — Tamil labels get clipped or wrap awkwardly; always test with actual translated strings, not the English source length.
- **Shipping without verifying font Tamil-glyph coverage** — many "supports all languages" fonts silently fall back to tofu boxes or unshaped/reordered glyphs for Tamil conjuncts; check the specific font file, don't trust the family name.
- **Truncating localized strings with code-unit-based ellipsis logic** — inherits every pitfall from `tamil-text-processing`; a truncated label can end mid-conjunct and render broken.

See `tamil-text-processing` for truncation and sorting, `tamil-transliteration` for romanized fallbacks, `tamil-content-writing` for idiomatic copy, and `tamil-swaram-vowels`/`tamil-aksharas` for the glyph inventories.
