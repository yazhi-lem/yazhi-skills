---
name: yazhi-trinity
description: Use when coordinating a three-product launch in the Yazhi ecosystem, or any work spanning the model, the corpus reader, and the keyboard, and when deciding whether a claim is intent, evidence, or a shipped release. Helps you keep every item in exactly one of three states so a roadmap is never presented as a fact.
---

Yazhi's three launch products form one trinity: the **model** is the mind, the **corpus reader** the memory, the **keyboard** the voice. Each product, claim, and asset is always in exactly one of three states — **Intent**, **Proof**, or **Release**. Most launch failures are state collapses: a roadmap read as proof, a benchmark read as a product, a demo read as a release.

## The three states

| State | Evidence required | Allowed language | Exit gate |
|---|---|---|---|
| **Intent** | Linked issue with owner, date, and a written acceptance gate | "will", "planned", "target" | Acceptance command or metric exists |
| **Proof** | Commit, test log, report path, or benchmark table reproducible from a clean checkout | "measured", "shows", "passes" | Gate command green for that repo; source cited |
| **Release** | Public URL, store listing, installed device, or named beta list | "live", "shipped", "available" | An external user can access it; a metric is recorded |

A state is entered only by attaching its evidence. "Green" is not a state; a named artifact is.

## Workflow

1. **Name the three lines at session start.** Read the release checklist, the repo's own current-status file, and the umbrella issue. Write each product's current state and evidence. Do not start from memory.
2. **Pick the one dot you will move.** State its current state and target state. A session moves one dot one state at a time; a launch moves all three only at the go/no-go.
3. **Never skip Proof.** Intent to Release is a press release for something nonexistent. If the gate evidence is missing, the work is Proof, not Release.
4. **Write the Intent gate before building.** It must be a command, a URL check, or a metric with a threshold, not "done" or "looks good". Example: the Rust test suite passes, or cited-answer rate is at least 90% on 100 reviewed answers.
5. **Attach Proof, do not describe it.** Link the commit and paste the test summary, report path, model size, or benchmark table with corpus and seed. If someone else cannot reproduce it, it is still Intent.
6. **Verify Release from outside.** Open the URL, install the build, or watch a named tester use it. Record the access evidence and the first metric. An internal demo is Proof.
7. **Publish the state to the launch workspace.** Update the umbrella issue, the brain note, and the public copy in the same pass; cite each with `source:`.
8. **Hold honestly.** If evidence is missing, mark the dot **held** with the reason and next date. Shipping two dots and naming the third is a success; pretending all three shipped is not.
9. **Record Unknown as Unknown.** When the corpus, eval, or licence cannot answer, abstain. Never infer a green from an absent red.

## The trinity at a glance

| Dot | Product | Proof artifact | Release artifact |
|---|---|---|---|
| 1 | Model | Eval report vs baseline, quantized size, safety report | Installable offline model or documented handoff |
| 2 | Corpus reader | Corpus validation, 100-answer citation review | Live reader plus the assembly UI |
| 3 | Keyboard | Rust tests, web build, permission dump | Store internal-track listing, tester install |

## Anti-patterns

- **Roadmap as release.** Future-tense copy on a live launch page. Reads as a broken promise.
- **Benchmark as product.** Quoting a tokenizer compression win to imply the model works. The number is Proof about the tokenizer, not the model.
- **Demo as proof.** A screen recording with no reproducible command, commit, or seed. It cannot be checked, so it is Intent.
- **Skipping the middle dot.** Issue to announcement with no test log between. This is the failure the three-state table exists to catch.
- **One green hiding two reds.** Marking the launch ready because the easiest dot passed. The trinity moves together at go/no-go, or the held dots are named.

Cross-reference `launch-planning` for tiers, sequencing, and go/no-go discipline; `yazhi-code-orient` for the repo map and `yazhi-work-start` for the person-specific task brief; and `org-release` for the release runbook behind the Release dot. For copy, apply `tone-of-voice-application` so state language stays direct and unhedged.
