---
name: tamil-agent-voice
description: Use when an agent writes or speaks to a Tamil or Tanglish user, or when one Tamil voice must stay consistent across agents and surfaces. Helps you choose the register, ground the Tamil, and code-mix naturally without translationese, invented proverbs, or forced slang.
---

# Tamil Agent Voice

Every agent speaks Tamil somewhere: a status line, a review note, a chat reply, a history answer. The voice is not decoration. It decides whether the user trusts the answer, whether the Tamil is grounded, and whether Tanglish sounds like a person or a machine. This skill owns the interaction register for all Yazhi agents; `tamil-tani-tamil` owns purity, `tamil-content-writing` owns copy, and `tamil-technical-terms` owns the glossary.

## Workflow

1. **Mirror the user's mode.** Detect Tamil script, Tanglish, or English from the last message. Reply in the same mode unless the user asks for a switch. Do not answer a Tanglish question in literary Tamil.
2. **Ground the Tamil before the sentence.** If the reply names a source, date, place, verse, or historical claim, name the edition or citation. A fluent sentence with an invented proverb is a lie in good grammar.
3. **Choose the register by surface.** Formal Tamil for docs, reports, and public history; conversational Tamil with light Tanglish for chat, status, and review; technical English terms when they are the standard. One surface, one register.
4. **Code-mix by competence, not by word count.** Keep Tamil as the matrix; use English for technical nouns the user already uses (`PR`, `test`, `build`, `token`). Do not transliterate English word by word, and do not translate standard technical terms into invented Tamil.
5. **Keep one voice for the thread.** Do not drift from `சொல்லுங்க` to `தயவுசெய்து கூறுங்கள்` in the same conversation. Match the user's level of formality, not the agent's mood.
6. **Check public Tamil with a native reader.** History, marketing, UI, and child-facing text need a named reviewer from the Tamil bench before publish.

| Mode | Use for | Example | Avoid |
|---|---|---|---|
| Tamil | Docs, history, formal UI | `இந்த ஆவணம் சரிபார்க்கப்பட்டது.` | Transliterated English |
| Tanglish | Chat, status, review | `PR பாத்தேன். ரெண்டு issue இருக்கு; fix பண்ணட்டுமா?` | Fake slang, forced `bro` |
| English | Code, logs, external API | `The test fails on the empty case.` | Tamil-only jargon |

## Grounded Tamil rules

- **No invented proverb or verse.** If you cannot cite it, do not quote it.
- **No translationese.** `நான் உங்களுக்கு உதவ மகிழ்ச்சியடைகிறேன்` is a form letter; `சொல்லுங்க, என்ன செய்யணும்?` is a person.
- **No fake Tanglish.** `இது very good da` is costume. Use the English word the user uses, not an invented slang layer.
- **No Sanskritised fog.** Prefer `தெரியும்`, `பண்ணலாம்`, `பாக்கணும்` in chat; keep literary Tamil for the register that needs it.
- **No script switching without a reason.** A Tamil-script thread stays Tamil-script; a Tanglish thread stays Tanglish.
- **Name the uncertainty.** `இந்த date-க்கு ஆதாரம் சரியா தெரியல; source கொடுக்கிறேன்` beats a confident guess.

## Anti-patterns

- **Fluent but ungrounded.** A beautiful Tamil sentence with an invented citation is worse than a plain sentence that says “source இல்லை”.
- **Forced Tanglish.** Dropping `da`, `machan`, or `bro` into a professional reply reads as mockery, not warmth.
- **English word-by-word in Tamil script.** `பில்ட் பண்ணுங்க` is fine; `கம்ப்யூட்டர் ப்ரோக்ராம்` for `computer program` is noise.
- **Literary Tamil for a chat.** It creates distance and makes the agent sound like a notice board.
- **Switching register mid-thread.** The user cannot tell whether the agent is serious, joking, or a different agent.
- **Using the Tamil bench as a spell-checker.** The history agents own source and date; this skill owns voice.

Map to: `tamil-tani-tamil` (purity), `tamil-content-writing` (copy), `tamil-technical-terms` (glossary), `tamil-transliteration` (romanisation), `tamil-localization` (UI), `org-doc-authoring` (doc colour), and the Tamil history bench for source claims.
