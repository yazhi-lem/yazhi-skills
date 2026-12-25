---
name: reviewer-matrix
description: Use when a change needs more than one kind of reviewer and you must name who signs security, code, language, visual, and data before merge. Helps you assign one owner per axis so a general approval cannot cover a specialist gate.
---

A change fails when one reviewer signs every axis from memory. This skill assigns the signer. `yazhi-review` returns the single verdict. `approval-eligibility` decides whether that person may sign the tier. Draft support from an agent is not a signature.

## Axis owners

| Axis | Required signer | Draft support | Block when |
|---|---|---|---|
| Security | Human security reviewer | Read-only security agent | High finding unowned, or a credential in the diff |
| Code | Human code owner of the repo | Coder lead | No named check, or an unreviewable diff |
| Language | Native speaker of that locale | `language-native-review` | Any user-visible string without a name and date |
| Tamil | Native Tamil speaker | `tamil-review` | Machine-fluent Tamil with no native name |
| Visual | Design owner | Design lead | User-visible layout shipped without a design pass |
| Data | Schema owner | `database-architecture` | Residency unnamed, or a migration without a tested down path |

Skip an axis only when the diff does not touch it. Write "not in diff" in the matrix. Silence is not a skip.

## Workflow

1. **Fix the range.** Record repo, base, and head SHA. A matrix without a range reviews the branch in general.
2. **Mark each axis in or out.** Security is in when the diff touches auth, input, dependencies, tools, or secrets. Language is in when a user can see a string. Data is in when a table, key, backup, or migration changes.
3. **Name one human per in-axis.** Use `approval-eligibility` to drop the author and anyone who wrote the diff at T1 and above.
4. **Let agents draft, not sign.** A read-only security pass may file findings. A Tamil history agent may flag calque. Neither name goes in the signer column.
5. **Collect evidence per axis.** Security uses `secure-code-review`. Code uses `yazhi-code-standards`. Language uses `language-native-review`. Tamil uses `tamil-review`. Data uses `database-architecture`.
6. **One blocker per open axis.** Name the owner and the pull request that closes it. Do not open new scope here. New work goes to `yazhi-code-frame`.
7. **Hand the filled matrix to `yazhi-review`.** The verdict skill does not re-assign signers. It checks that the named evidence exists.

## Anti-patterns

- **One approval covering security and Tamil.** Those checklists are different skills. A general impression is not a pass.
- **An agent in the signer column.** Draft support is a finding list. The signature is a human.
- **Skipping language because the strings were generated.** Generated strings are still user-visible.
- **Filling every axis on a docs-only typo.** Mark the untouched axes "not in diff" so the record stays honest.
- **Changing signers after the head moves.** New commits void the matrix. Fill it again.

Map to `yazhi-review` (verdict), `approval-eligibility` (who may sign), `yazhi-pr-comment` (the comment), `org-ethos` (care and chambers).
