---
name: backlog-management
description: Use when a backlog has become a wall of trackers with no child issues, duplicate epics, competing priority labels, or no way to answer "what is in flight, who owns it, when will it land". Helps you refactor it into one ranked, owned, estimated queue.
---

A backlog is an operating system, not an archive. The test is simple: from the open issues alone, a senior engineer should be able to say what is in progress, what is blocked, who is accountable and what ships next. When that takes more than five minutes, the backlog is hiding the work.

## Diagnose before you edit

| Symptom | What it usually means |
|---|---|
| 20+ trackers and one task | Work is tracked as prose, not leaves |
| Same gap in two issues | Duplicate epics competing for attention |
| `priority: P0`, `priority-1`, `Next`, `m0` all in use | No single ranking language |
| Many unowned P0s | Accountability is implied, not assigned |
| Trackers open for months | No exit gate or re-baseline |
| Every task is XL | No decomposition; nothing can finish |

## Workflow

1. **Count.** Trackers, leaves, unowned issues, duplicates, issues untouched for 30 days. Write the numbers down; they make the cleanup reviewable.
2. **Keep one index per programme.** A scorecard or umbrella links to child trackers; it does not repeat their checklists. If two issues own the same work, pick the child and close or absorb the other.
3. **Use one priority scale.** `P0` blocks the first customer, `P1` is needed in the first quarter, `P2` is hardening. Delete legacy labels; a reader must not need a decoder.
4. **Make leaves atomic.** A leaf is one outcome, one owner, 1–5 days, and a verifiable finish. Trackers hold only indexes, milestones and links.
5. **Give every leaf a done condition.** A test, a measured number, a command, or a demo. “Implement X” is not done.
6. **Estimate every leaf.** T-shirt size plus person-days. Unestimated work cannot be ranked against capacity.
7. **Encode dependencies.** Use blocked-by links or a sub-issue hierarchy. Prose is not a dependency.
8. **Assign one name.** No team-owned P0s. If the owner is unknown, the issue is a decision, not a task.
9. **Apply a WIP limit.** Per person, at most two leaves in progress. More work in progress means less work finished.
10. **Review weekly.** Now / Next / Blocked / Slipped. Close what is done, re-date what slipped, and stop starting new work until the blocked column shrinks.

## Definition of ready and done

| Gate | Checks |
|---|---|
| Ready | Outcome, owner, estimate, done condition, dependencies, rollback/risk note |
| In progress | Branch or draft PR linked; no more than two per person |
| Done | Tests and evidence linked; parent tracker updated; docs updated |
| Closed | No follow-up hidden in a comment; new work has its own issue |

## Anti-patterns

- **Tracker inflation.** One tracker per theme with every task inside it makes burn-down impossible. Trackers index; leaves deliver.
- **Priority-label pluralism.** Three priority systems mean no priority system.
- **Silent unticking.** Closing a tracker whose children are not done hides the gap; close only on the exit gate.
- **Zombie issues.** A P1 untouched for a quarter is either not P1 or not real. Re-date or close it.
- **Assigning to a team.** A team cannot be paged; a person can.

For milestone and estimate structure, see `project-planning`; for the change record, see `change-management`; for repo hygiene, see `engineering-structure`.
