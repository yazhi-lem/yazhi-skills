---
name: approval-eligibility
description: Use when deciding whether a named person may approve a merge, a schema change, a release, or a production deploy. Helps you match the approver to blast radius and stop the author from signing their own high-risk change.
---

An approval is a control only when the signer is allowed to sign. This skill owns eligibility. `change-management` owns the tier and the change record. `yazhi-review` owns the verdict. An agent may recommend a signer. It may not be the signer.

## Who may sign

| Tier | Eligible signer | Not eligible |
|---|---|---|
| T0 | Author plus one other human, docs or behaviour-neutral refactor only | A sole author when strings, child data, or credentials are in the diff |
| T1 | One human who did not write the diff | The author alone |
| T2 | Owning human plus on-call. Add security when auth, tenancy, or citizen data moves | The author. One person counted as both owner and on-call |
| T3 | Two named humans on the change board | Any single person. Any agent. The author |

Unknown tier is T2 until someone proves it is lower. Tiers come from `change-management`. Do not invent a second scale.

## Workflow

1. **Name the tier before naming people.** Read the diff for schema, auth, deletion, payment, child data, and user-visible language. If any of those are present, the tier is at least T2.
2. **List candidate signers as people.** A role label such as "security" is not a signer. Record the person's name.
3. **Disqualify the author at T1 and above.** Self-approval exists only at T0, and only when the diff has no user-visible language, no child data, and no credential.
4. **Require independent humans.** T2 needs two humans. T3 needs two board humans. The same human cannot fill two seats.
5. **Bind the approval to the head.** Record name, date, and the commit SHA. New commits after that SHA void the approval.
6. **Block the merge when eligibility fails.** A green test run does not replace a missing signer. Send the content review to `yazhi-review` and the matrix to `reviewer-matrix`.
7. **Hand the record onward.** Deploy fields stay in `change-management`. A release stays in `org-release`. Language sign-off stays in `language-native-review`.

## Record

| Field | Required value |
|---|---|
| Tier | T0, T1, T2, or T3 |
| Signers | Legal names, one per seat |
| Head | Full commit SHA |
| Date | Calendar date of the signature |
| Disqualified | Author, and anyone who wrote the diff |

## Anti-patterns

- **The author approving their own schema or auth change.** The person who wants the change is not the control.
- **A role stamp with no person.** "Security approved" cannot be audited a month later.
- **An agent merging T2 or T3.** Recommendation is allowed. The signature is human.
- **Reusing an approval after new commits.** The signature covered a different tree.
- **One on-call counted twice.** Owner and on-call are two seats when they are two people.

Map to `change-management` (tier and record), `reviewer-matrix` (which axis), `org-release` (release confirm), `yazhi-review` (verdict).
