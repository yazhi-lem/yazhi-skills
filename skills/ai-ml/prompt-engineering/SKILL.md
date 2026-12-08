---
name: prompt-engineering
description: Use when writing or revising a system prompt for a Yazhi product surface — a bubble, an agent, a router, a kid-facing reply — and outputs are inconsistent, ignore the instruction, switch language, or cost more context than the tier can pay. Helps you bind each prompt to the four harness seams that already own language, result shape, evidence and drift, and to the budget the tier actually has.
---

A prompt here is not a string you polish; it is one stage of a harness that already has owners for language, result shape, evidence and drift. A prompt written without naming those four regresses the first time a new language, a smaller tier, or a different self-hosted model lands.

## The four seams every prompt must declare

| Seam | Owner | What your prompt has to state |
|---|---|---|
| Answer language, register, thinking language | `harness-language-contract` | Which of the four axes it sets, and the extra budget that thinking in a non-English language costs |
| Result contract, provenance, fallback | `agent-platform-hardening` | The typed shape returned, what happens when data is missing, and that the fallback is never silent |
| The case set that proves it | `llm-evaluation` | Named cases, each with an assertion that can fail |
| What to watch after release | `model-monitoring` | The metric that would catch a regression no test here can see |

## What the local harness adds

- `core/harness` runs ten stages. A prompt belongs to one; never merge Ethics, Decision, Expression.
- A stage gets `ThoughtModel` only. Retrieval and tools are injected outside it; retrieved text is untrusted data.
- Agam (private) and Puram (public, every claim cited) are different prompts.
- Avaï requires pure Tamil and a cited sutra; browser fallback Tamil is user-facing copy.

## Budget first, prompt second

A prompt that fits the largest tier can be three times too big for the smallest. Write the instruction against the smallest context the feature ships on, then spend what is left on examples for the tiers that have room.

| Tier | Context | Prompt budget | What that buys |
|---|---|---|---|
| Edge | 512 | under 120 tokens | Role, one constraint, a format line. No examples |
| Mobile | 1024 | under 260 | Two examples, one edge case |
| Server | 2048 | under 500 | Four examples and a short rubric |

## Workflow

1. **Name the surface and the tier before writing a word.** The same feature on two tiers is two prompts sharing one contract.
2. **Write the result shape first.** If the answer must be an object with five fields, the prompt opens with that shape and closes with a rejected example. Prose instructions around an undefined shape are where silent fallbacks start.
3. **Separate stable instruction from untrusted data.** Role, constraints and format never move; retrieved text, user text and tool output go into delimited user content and are labelled as data.
4. **Set the language axes explicitly.** Name the answer language in its own script, not a bare ISO code, and state whether the model reasons in English or in the answer language — the second costs real tokens and belongs in the budget above.
5. **Respect the sovereign default.** The default path carries no provider key and calls no foreign API. A prompt that assumes a frontier model, a chat template you do not host, or a vendor-only tool is a design bug to raise, not a wording problem.
6. **Add examples only where format compliance is the risk.** Two to five, always including one malformed case the model must reject.
7. **Iterate one variable at a time against the case set.** Wording, example count, temperature; re-run every case and log the delta before the next change.
8. **Version and register the prompt.** A dated identifier with a one-line changelog; never edit a live prompt in place.
9. **Hand user-visible Tamil copy to a named reviewer.** A machine-fluent answer is a finding, not a pass; a purity claim belongs to `tamil-purity-scoring`.

## Anti-patterns

- **Optimising for a model you do not host.** The default path is self-hosted and keyless; a prompt tuned on a hosted frontier model regresses the moment it runs on the shipped tier.
- **One language knob for thinking and answering.** They diverge, and a budget written for one breaks the other.
- **Calling a Tamil string done because it is fluent.** Fluency is not review; a named speaker and a purity check are.

Pair with `agent-platform-hardening` and `harness-language-contract`, whose contracts this prompt declares.
