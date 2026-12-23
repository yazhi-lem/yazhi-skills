---
name: project-planning
description: Use when turning a goal into a deliverable plan — a quarter, a launch, a multi-team project, or a single epic with no dates, owners, or exit gates. Helps you produce a milestone plan that a PM can run and a reviewer can audit, instead of a list of wishes.
---

A plan is not a list of tasks. It is a set of promises: this outcome, by this date, owned by this person, with this evidence, and this is what we will cut if it slips. Google's engineering practice is to make work small, measurable and reviewable; program management adds the dates, dependencies and trade-offs that keep many small changes moving in one direction.

## The plan contract

Every project, epic or quarter gets these ten fields before work starts. A missing field is an open risk, not a formatting nit.

| Field | Question it answers |
|---|---|
| Outcome | What is different for a user when this is done? |
| Non-goals | What are we explicitly not doing? |
| Milestones | What are the 2–4 checkpoints, each with an exit gate? |
| Work breakdown | Which leaves are 1–5 days each? |
| Owner | One named person per leaf, not a team |
| Estimate | T-shirt size plus person-days |
| Dependencies | What must land first, linked by issue number |
| Risks | Top 3, each with trigger and mitigation |
| Metrics | What number proves the outcome? |
| Review cadence | When the plan is re-scored, and by whom |

## Workflow

1. **Write the outcome as a sentence a customer would recognise.** "Ship billing" is a topic; "A tenant can read an invoice that matches the ledger" is an outcome.
2. **Name the non-goals.** The fastest way to keep scope honest is to write what will not be built this cycle.
3. **Set 2–4 milestones, not 12.** Each milestone has an outcome and an exit gate (a test, a demo, a measured number). This mirrors Google's "small, reviewable changes" applied to delivery.
4. **Break work into leaves of 1–5 days.** If a leaf is larger, split it; if smaller, merge it. A leaf must be finishable and verifiable by one person.
5. **Estimate in ranges, not points.** Record optimistic and likely person-days; a single number hides uncertainty.
6. **Map dependencies explicitly.** Use issue links or a blocked-by field. Prose dependencies are forgotten in the second week.
7. **Rank by risk-adjusted value.** High value plus high uncertainty first; cheap unblockers next; polish last.
8. **Allocate against real capacity.** Subtract meetings, support and CI queue time. If the plan needs 120% of capacity, cut scope now, not in week three.
9. **Publish one page and one live view.** The page states the plan; the issue tracker states the current state. Keep them linked, not duplicated.
10. **Re-score weekly.** Update Now / Next / Blocked / Slipped. Re-baseline dates rather than silently letting them rot.

## Estimation defaults

| Size | person-days | Use for |
|---|---:|---|
| S | ≤ 1 | A config change, a test, a doc fix |
| M | 2–4 | One endpoint, one migration, one adapter |
| L | 5–10 | A vertical slice across two components |
| XL | > 10 | Split before planning; XL is a project, not a task |

## Anti-patterns

- **Milestone-free epics.** A tracker with 20 checkboxes and no dates cannot be scheduled or audited.
- **Team owners.** "Backend team" has no single accountable person; ownership diffuses and the work stalls.
- **Planning to 100% capacity.** No slack means the first incident or CI outage becomes a schedule slip.
- **A plan that never changes.** A stale date is worse than an honest slip; re-baseline weekly.
- **Confusing activity with outcome.** "Refactor X" is work; "p95 under 300 ms" is the outcome.

For delivery mechanics, see `change-management`; for the issue queue, see `backlog-management`; for repo structure, see `engineering-structure`.
