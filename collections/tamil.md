# Collection — Tamil

For anyone producing or processing Tamil text, fonts, keyboards, or language tooling. Tamil is the largest domain in this repo, so it gets its own collection instead of hiding inside `indic/`.

## Script and text

| Task | Skills |
|---|---|
| The complete letter inventory (247 aksharas) | [`tamil-aksharas`](../skills/tamil/tamil-aksharas/SKILL.md) |
| Vowels and dependent signs in code | [`tamil-aksharas`](../skills/tamil/tamil-aksharas/SKILL.md) |
| Truncate, sort, index, or regex-match Tamil strings | [`tamil-text-processing`](../skills/tamil/tamil-text-processing/SKILL.md) |
| Tamil ↔ Latin romanization | [`tamil-transliteration`](../skills/tamil/tamil-transliteration/SKILL.md) |
| Convert Bamini/TSCII/TAB legacy text | [`tamil-legacy-encodings`](../skills/tamil/tamil-legacy-encodings/SKILL.md) |
| Tamil numerals and clerical symbols | [`tamil-numerals-symbols`](../skills/tamil/tamil-numerals-symbols/SKILL.md) |
| Carnatic swaram notation | [`tamil-swaram-notation`](../skills/tamil/tamil-swaram-notation/SKILL.md) |

## Writing and product surface

| Task | Skills |
|---|---|
| Original Tamil copy that reads as Tamil | [`tamil-content-writing`](../skills/tamil/tamil-content-writing/SKILL.md) |
| Shared agent voice for Tamil output | [`tamil-agent-voice`](../skills/tamil/tamil-agent-voice/SKILL.md) |
| Pure-Tamil register (தனித்தமிழ்) | [`tamil-tani-tamil`](../skills/tamil/tamil-tani-tamil/SKILL.md) |
| Choose or coin a technical term | [`tamil-technical-terms`](../skills/tamil/tamil-technical-terms/SKILL.md) |
| UI layout, fonts, dates, numbers | [`tamil-localization`](../skills/tamil/tamil-localization/SKILL.md) |
| Keyboard / IME / transliteration input | [`tamil-input-methods`](../skills/tamil/tamil-input-methods/SKILL.md) |
| Search and NLP over Tamil morphology | [`tamil-morphology-nlp`](../skills/tamil/tamil-morphology-nlp/SKILL.md) |
| Measure corpus purity | [`tamil-purity-scoring`](../skills/tamil/tamil-purity-scoring/SKILL.md) |
| Native sign-off before Tamil copy merges | [`tamil-review`](../skills/tamil/tamil-review/SKILL.md) |

## Order of use

1. Decide whether you are handling **characters** (`aksharas`, `swaram-vowels`, `text-processing`) or **words** (`morphology-nlp`, `technical-terms`, `purity-scoring`).
2. For product copy, start at `tamil-content-writing`, then `tani-tamil` or `technical-terms` for register and vocabulary.
3. For UI, `tamil-localization` owns the surface; the script skills own the glyphs.

Boundary: cross-script and cross-language seams belong to [`indic/`](./indic.md); `indic-transliteration` owns generic romanization, `tamil-transliteration` owns the Tamil scheme. Native-speaker review is required before any Tamil copy merges — [`tamil-review`](../skills/tamil/tamil-review/SKILL.md) owns the Tamil pass, [`language-native-review`](../skills/indic/language-native-review/SKILL.md) owns the record, and [`yazhi-review`](../skills/yazhi-purpose/yazhi-review/SKILL.md) owns the verdict.
