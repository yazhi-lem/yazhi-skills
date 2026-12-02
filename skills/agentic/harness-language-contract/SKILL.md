---
name: harness-language-contract
description: Use when an agent harness serves more than one language or register — Tamil script, romanized "Tanglish", code-mixed input, English — and must decide what language to think in and what language to answer in. Helps you make language an explicit, validated contract instead of a heuristic buried in a prompt, so a multilingual product stops answering in the wrong language.
---

In a monolingual product, language is a prompt decoration. In a multilingual one it is a contract with several independent axes, and conflating them is how a Tamil-first product ends up thinking in English and answering in neither. This skill owns the language seam of a model harness; `indic-multilingual-content` owns the copy itself and `tamil-transliteration` owns the romanization scheme.

## The four axes

| Axis | Detected from | Stored as | Consumed by |
|---|---|---|---|
| Script language | Unicode block of the query | `ta`, `hi`, `en`, … | Answer instruction, eval |
| Input form | Script vs Latin letters vs both | `script` / `romanized` / `mixed` | Register, transliteration, routing |
| Register | Lexicon of colloquial and slang markers | `neutral` / `colloquial` / `slang` | Tone of the answer |
| Thinking language | Explicit request parameter | `en` / `ta` / … | System prompt, stage token budget |

Mixed input (`இது romba kastam`) is its own class, not "Tamil". It carries both a script and a romanized register signal, and treating it as plain Tamil loses the register.

## Workflow

1. **Detect on the characters, never on a translation.** Count script letters against Latin letters, and treat "script present plus romanized tokens" as `mixed`. Do not ask a model to detect the language it is about to answer in.
2. **Keep register detection in a data file.** A lexicon of markers loaded once and cached; a hardcoded marker list in code is a file you cannot extend without a deploy.
3. **Make thinking language independent of answer language.** They are separate inputs with separate effects: thinking in Tamil rewrites the system prompt and needs a materially larger per-stage token budget (a 320-token first stage may need 800), while the answer instruction stays on the caller's language. Prove both in one test.
4. **Prefer the client's hint over a server heuristic.** If a surface already knows the language — a WhatsApp handler that detected it — read it. A server heuristic that overrides an explicit hint is worse than no hint.
5. **Validate the shape, not a closed list.** An open pattern such as `^[a-z]{2,3}(-[a-z]{2,3})?$` admits a new language without a code change; a hardcoded `{ta,en}` list means every new language is a proto change, a deploy, and a review.
6. **Resolve the tag before it reaches the prompt.** Carry `name`, `native_name`, and `script` with the code and write "Answer in Tamil (தமிழ்), in Tamil script." Models follow that far more reliably than "answer in ta".
7. **Treat the interpolated value as untrusted input.** A `language` string spliced into a prompt is a prompt-injection vector; validate it as a security control, not as hygiene.
8. **Mirror the resolved value into the request context.** Audit, session memory, and tools must read the same language the answer used; a second copy drifts the moment one path is missed.
9. **Assert the answer, not only the routing.** A case that checks `detected=ta` and stops will pass while the model answers in English. Assert the script of the returned text, and run the suite offline with a scripted model so it stays a CI gate.

## Anti-patterns

- **A bare ISO code in the instruction.** "answer in ta" is followed inconsistently; the native name plus script is not.
- **Inferring language server-side over a client hint.** It silently breaks the surface that already sends the right value.
- **One "language" knob for thinking and answering.** They diverge, and the token budget assumes they don't.
- **A closed allowlist for language tags.** Every new language becomes a schema change in a product whose direction is more languages.
- **Testing non-ASCII through a shell that mangles it.** A detection "failure" from a mangled query string is a test bug; re-send as proper UTF-8 before touching the detector.
- **Asserting only the route.** Routing tests go green while the answer is in the wrong script.

Follow `agentic-platform-hardening` for the surrounding result contract, `llm-evaluation` for the case set, `prompt-engineering` for versioning the instructions, and `tamil-text-processing` for handling the returned text.
