---
name: change-management
description: Use when a change is about to leave the branch — a production deploy, a schema migration, an auth or tenancy change, or any customer-visible behaviour change — and you need a change record, approval path and rollback that does not depend on tribal knowledge. Helps you ship small, reversible changes instead of risky big-bang releases.
---

Google SRE treats change as the main source of outages and the main source of progress at the same time. The answer is not to slow down; it is to make changes small, observable, canaried and reversible, with the approval proportional to blast radius. A change record is the artefact that proves those properties before the change runs.

## Classify the risk first

| Tier | Examples | Approval | Rollout |
|---|---|---|---|
| T0 | Docs, tests, internal refactor with no behaviour change | Author + one reviewer | Direct |
| T1 | Additive API field, new read path, non-breaking UI | Owning team reviewer | Normal deploy |
| T2 | Schema change, auth/tenancy path, model routing, quotas | Owner + on-call + security/PM as applicable | Canary 5–10%, observe ≥ 30 min |
| T3 | Data deletion, key rotation, payment, cross-tenant behaviour | Named change board (2 humans) | Canary + explicit go/no-go checkpoint |

If you cannot name the tier, assume T2 until proven otherwise.

## The change record

Write these fields in the PR or change ticket. A missing field blocks the change.

1. **What changes** — one sentence in user terms.
2. **Why now** — the issue or incident that justifies it.
3. **Blast radius** — tenants, regions, tables, credentials, jobs affected.
4. **Rollback** — the exact command and the data implications. “Revert the PR” is not a rollback for a migration.
5. **Observability** — the metric, log or alert that will show success and failure.
6. **Rollback trigger** — a numeric threshold chosen before deploy: error rate, latency, queue depth.
7. **Approvals** — named people, not roles.
8. **Comms** — who is told before, during and after.

## Workflow

1. **Keep the change small.** One reviewable unit; split a security-relevant change from an unrelated refactor so each can be judged on its own.
2. **Write the change record before the diff is fully ready.** It exposes missing rollback and observability early.
3. **Verify pre-flight as pass/fail items.** Backups taken, migration tested, feature flag present, dashboards live, on-call aware.
4. **Get the tier-appropriate approval.** Self-approval is only acceptable at T0. Who may sign is `approval-eligibility`.
5. **Deploy behind a flag or to a canary.** Compare the success metric against the previous window, not against a feeling.
6. **Hold the observation window.** No “it looks fine, continue” inside five minutes.
7. **Roll back on the trigger, not after debate.** The trigger was agreed when nobody was stressed.
8. **Record the outcome.** Actual times, incidents, follow-ups. A change record without an outcome is a plan, not a record.
9. **Review T2/T3 changes within five business days.** What surprised us? What would we automate next?

## Anti-patterns

- **Big-bang release.** A 190-file deploy cannot be rolled back cleanly and cannot be reviewed honestly.
- **Rollback by memory.** If the command is not written and rehearsed, it will be improvised during the incident.
- **Self-approved T2/T3.** The person who wants the change is not the control.
- **No observation window.** Canary without a comparison window is just a slower deploy.
- **Deleting the change record.** Future incidents need the history; keep it linked to the PR and the release tag.

For the plan and milestone cadence, see `project-planning`; for the deploy procedure, see `deployment-runbook`; for the queue, see `backlog-management`.
