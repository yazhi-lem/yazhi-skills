---
name: maintainer-role
description: Use when a repository needs a named maintainer, merge rights, or a backup for when that person is away. Helps you keep one owner for review eligibility and stop a health pass from being mistaken for ownership.
---

A repository without a named maintainer accumulates approvals from whoever is online. This skill owns the role. `yazhi-code-maintain` owns the dated health pass. `approval-eligibility` owns whether that person may sign a given tier. `engineering-structure` owns where files live.

Two names is the minimum. One maintainer is a single point of failure.

## Rights

| Situation | Primary | Backup |
|---|---|---|
| T0–T1 in this repo | May merge after an eligible review | Same, when primary is away |
| T2 schema, auth, or citizen data | Escalates. Does not self-approve | Same limit |
| T3 deletion, keys, payment | Change board only | Change board only |
| Away more than 2 business days | Backup covers T0–T1 | Names a second backup before leaving |
| Own diff at T1 or above | Cannot sign | Cannot sign |

## Workflow

1. **Name the primary and one backup.** Both are people. A team name is not a maintainer. Write both in the repo README or the ownership file. A chat message is not the record.
2. **State merge rights in one paragraph.** Point at `approval-eligibility` for the tier rules. Do not copy the tier table into the README.
3. **Write the absence path.** If the primary is unreachable for 2 business days, the backup may merge T0 and T1 only. T2 and T3 wait.
4. **Separate ownership from health.** A `yazhi-code-maintain` note can recommend a fix. It does not appoint or remove a maintainer.
5. **Disqualify self-review.** The maintainer who wrote the diff does not sign it at T1 or above. Pick the backup or another eligible human.
6. **Change owners in their own commit.** Adding a feature and swapping the maintainer in one diff hides the rights change.
7. **Re-check names quarterly.** Use the `yazhi-ops` monthly or quarterly loop. Remove a name the week the person stops owning the repo.

## Anti-patterns

- **Whoever is online merges.** Eligibility becomes a race, and T2 lands without the owner.
- **A health note treated as an appointment.** The note is evidence. The role change is a separate decision.
- **One maintainer and no backup.** Leave and illness stop the repo.
- **The maintainer signing their own schema change.** Ownership is not an exemption from `approval-eligibility`.
- **Rights that live only in chat.** The next agent cannot find them, so it invents a signer.

Map to `approval-eligibility`, `yazhi-code-maintain`, `engineering-structure`, `yazhi-ops`, `reviewer-matrix`.
