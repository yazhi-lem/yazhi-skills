---
name: org-impactful-change
description: Use when opening or reviewing a change in a repository — a pull request, a doc edit, or a config change — and you want it to land within the 48-hour gate without rework, especially when it touches localized strings, child-facing code, or another repo's contract. Helps you write the scope, evidence, and honest status that a reviewer can verify instead of trust.
---

A change is the unit of work, and it is not always a pull request: code moves as a PR, a contract as a doc edit, behaviour as a config change. Whatever the shape, a second human reviews it within 48 hours and the tracker flags any open PR past that line. The gate only works if the change states what it alters, what proves it works, and what it deliberately leaves undone. `org-healthy-code` owns the diff; this skill owns the write-up and the review path.

## Why the word is "change"

Naming a work item a PR decides what gets written. A doc-only correction gets no PR, so it gets no evidence, so it merges on trust; a config change is "just a flag" and ships without a rollback note. Calling all three a **change** forces the same six sections on each.

## The change contract

| Section | Content | Why a reviewer needs it |
|---|---|---|
| What changed | One sentence, behavior-level not file-level | Lets them decide whether to read at all |
| Why | The issue, the plan, or the incident | Distinguishes planned work from drive-by |
| Evidence | Command run, output, screenshot, or test name | Verification instead of trust |
| Contract impact | Which repo/proto/doc contract, and merge order | Prevents the broken-consumer merge |
| Status | `done` / `draft` / `plan only` — never ambiguous | சொல்லிய வண்ணம் செயல் |
| Gaps | What is not done and who owns it | Stops "done" from being a lie |

## Workflow

1. **Name the shape, then the scope in one behavior sentence** — "the keyboard now suggests sandhi-joined forms" beats "update Kotlin files". The shape (PR, doc, config) decides the evidence: a test run, a rendered page, or a before/after setting with a rollback line. If the sentence needs "and", split the change.
3. **Link the source of truth.** Issue, ADR, or runbook. If there is none, the change is unexplained work and should be a draft until the plan exists.
4. **Attach evidence, not adjectives.** The command you ran and its output, the test name and its assertion, the screenshot, or the rendered doc. "Tested locally" is not evidence.
5. **Flag localized strings for native review.** Every user-visible localized string needs a native-speaker pass before merge; list the reviewed strings in the change so the reviewer does not have to hunt for them.
6. **Flag child-facing and data-moving changes.** Anything reachable by a child needs the child-safety gate; anything sending data off-machine needs the data-residency sign-off. Say so in the change, not in a DM.
7. **Declare contract impact and merge order.** If the change touches a proto, schema, or doc contract, name the consumer repo and the order — see `org-cross-repo-change`. A silent breaking change is the most expensive defect in the ecosystem.
8. **Set the status honestly and keep it current.** Open as draft if the work is not finished; mark `done` only when the gaps section is empty. Update the status when the review changes the plan.

## Anti-patterns

- **A change that "closes #N" while blocked.** The issue stays open, the claim rots, and triage cannot tell what is real — verify merge state and checks first.
- **Scope creep in the description.** Adding "also refactored X" makes the diff look large and the reviewer skim; split it.
- **No evidence section.** The 48-hour gate becomes a social gesture; reviewers approve what they did not verify.
- **"It's just a doc/config change."** The shape with the least evidence breaks consumers most often; both carry contract impact.
- **Shipping a localized string without native review.** The most common care failure and the one users notice first.
- **Marking a change done with known gaps.** Breaks சொல்லிய வண்ணம் செயல் and leaves the next reader to discover the gap in production.

Follow `org-healthy-code` for the diff itself; `yazhi-code-writeup` for the issue/change body and the `gh` create flow; `org-ethos` for the அறம் and அன்பு gates; `org-issue-triage` when the change closes an issue; `org-release` when the change is part of a release; `technical-documentation` when the change moves docs.
