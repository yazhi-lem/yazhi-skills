---
name: tamil-aksharas
description: Use when you need the complete Tamil letter inventory (aksharas / அட்சரம், natively எழுத்து) — the 247-letter grid, the twelve vowels and their dependent signs, a keyboard layout, font coverage test, education app, or collation routine — or when deciding what counts as "one letter" in Tamil. Helps you generate the grid from its base glyphs instead of hardcoding it, encode vowels in logical order, and avoid shipping an "alphabet" that misses Grantha letters, aytham, or numerals.
---

The Tamil syllabary (அரிச்சுவடி) is a closed inventory of **247 letters**, each one akshara to a native reader whatever the code-point count. Enumerating "the alphabet" from the Unicode block fails both ways: it lists signs as letters and cannot contain the 216 compounds, which exist only as sequences.

## The 247-letter inventory

| Class | Native name | Count | Composition |
|---|---|---|---|
| Vowels | உயிர் (uyir) | 12 | அ ஆ இ ஈ உ ஊ எ ஏ ஐ ஒ ஓ ஔ — 1 code point each (U+0B85–U+0B94) |
| Pure consonants | மெய் (mei) | 18 | 18 bases + pulli ் (க் ங் ச் … ன்) |
| Compounds | உயிர்மெய் (uyirmei) | 216 | 18 × 12 (க கா கி …) — base alone, or base + sign |
| Special | ஆய்தம் (aytham) | 1 | ஃ (U+0B83) |
| **Total** | | **247** | |

## The 18 consonants by native class

Traditional order (வரிசை): க ங ச ஞ ட ண த ந ப ம ய ர ல வ ழ ள ற ன.

| Class | Meaning | Members |
|---|---|---|
| வல்லினம் (vallinam) | hard/stop | க ச ட த ப ற |
| மெல்லினம் (mellinam) | soft/nasal | ங ஞ ண ந ம ன |
| இடையினம் (idaiyinam) | medium/approximant | ய ர ல வ ழ ள |

## The twelve vowels and their signs

A vowel has **two glyph families**: an independent letter word-initially, a dependent sign after a consonant — /i/ is இ in இலை but ி in மி. Most vowel bugs come from confusing them, or from assuming memory order matches screen order: ெ ே ை render *left* of the consonant they follow; ொ ோ ௌ split around it.

| Sound | Letter | Sign on க | Code point | Placement |
|---|---|---|---|---|
| a | அ | க (inherent) | — | — |
| ā | ஆ | கா | U+0BBE | right |
| i | இ | கி | U+0BBF | right |
| ī | ஈ | கீ | U+0BC0 | right |
| u | உ | கு | U+0BC1 | below/ligated |
| ū | ஊ | கூ | U+0BC2 | below/ligated |
| e | எ | கெ | U+0BC6 | **left** |
| ē | ஏ | கே | U+0BC7 | **left** |
| ai | ஐ | கை | U+0BC8 | **left** |
| o | ஒ | கொ | U+0BCA | **split** |
| ō | ஓ | கோ | U+0BCB | **split** |
| au | ஔ | கௌ | U+0BCC | **split** |

Pulli ் (U+0BCD) removes the inherent vowel. Kuril/nedil is phonemic — கடி "bite" vs காடி "vinegar" — so folding must decide whether to preserve it (`tamil-transliteration`).

## Workflow

1. **Generate the uyirmei rows.** Per consonant: mei = C + ், the a-row is C alone, the other 11 are C + the sign above. க: க் க கா கி கீ கு கூ கெ கே கை கொ கோ கௌ — 18 × 13 + 12 + 1 = 247.
2. **Decide whether "complete" includes Grantha.** ஜ ஶ ஷ ஸ ஹ and க்ஷ each take the full 13-form row; ஸ்ரீ is a ligature. Omit them and ஜூன் is untypeable.
3. **Encode logical order.** Consonant first, sign second, even for left-side signs: கெ is க + ெ in memory; the shaper reorders. Never pre-reorder or hand-decompose a split sign — NFC-normalise.
4. **Count aksharas as grapheme clusters, never code points** (`tamil-text-processing`): க் and கா are 2 code points, 1 akshara.
5. **Collate in varisai order** — uyir, aytham, then consonant rows by vowel; `Intl.Collator('ta')`/ICU already do this. Never sort by code point.
6. **Round-trip test** all 247 + Grantha rows for tofu, stranded signs and NFC stability; include ௦–௯, ௰ ௱ ௲.

## Anti-patterns

- **Enumerating the Unicode block as "the alphabet"** — it holds signs that are not letters, and no compounds.
- **Counting code points as letters** — reports வணக்கம் as 7 letters instead of 5.
- **An independent vowel after a consonant** (க + இ meaning கி) — the classic IME bug; breaks search.

Slicing: `tamil-text-processing`. Shaping: `tamil-localization`. Romanisation: `tamil-transliteration`. Input: `tamil-input-methods`.
