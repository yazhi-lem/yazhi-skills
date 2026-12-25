---
name: code-architect
description: Use when a change crosses a module, service, package, or client boundary and you need a scalable design that stays readable — contracts, data ownership, failure modes, observability, and rollout. Helps you keep the service thin and the site composable; concrete code and asset style belongs to `code-designer`.
---

Architecture is the set of boundaries the next change must cross. This skill owns the cross-stack decisions that keep a Python service and a Next.js site readable as they grow: ownership, contracts, data, failure, and rollout. `code-designer` owns code/asset style; `org-service-boundaries` owns generic placement.

## Architecture decisions

| Decision | Scalable default | Reject |
|---|---|---|
| Boundary | One owner per capability; service orchestrates, model owns weights, site consumes contracts | Shared logic copied into a client or handler |
| Contract | Versioned proto, OpenAPI, or TypeScript type; additive change first | Breaking a consumer without a merge order |
| Data | One authoritative store; Postgres for typed rows; no second vector engine | Dual writes or a JSON column replacing a table |
| Failure | Timeout, bounded retry, circuit breaker, graceful degradation | Silent fallback or bare `except: pass` |
| Observability | Span, metric, and structured log on every new I/O path | Secrets, prompts, or high-cardinality attributes |
| Tests | Behaviour-level tests, contract fixtures, failure injection | Global monkeypatches, sleeps, or assertion-free tests |
| Rollout | Compatible version, flag, tested rollback, staged proof | A big-bang merge with no rollback |

## Workflow

1. **Read the current architecture and constraints.** Read the service's `CONTEXT.md`/`docs/GUIDE.md`, the site's `docs/SITE.md`, `docs/data/architecture.md`, and relevant decisions. Do not design from memory.
2. **State the capability and the data it touches in one sentence.** If the sentence needs "and" to join unrelated outcomes, split the design.
3. **Choose the owner and the narrowest seam.** Extend an existing service, package, registry, or route. Name what stays untouched.
4. **Define the contract and merge order.** Version the contract, make the producer additive first, and sequence consumer tolerance before the break.
5. **Model the data and migration.** One source of truth, tenant/residency keys, numbered migration, rollback. Catalogue the table in the same change. Schema detail is `database-architecture`.
6. **Design failure, observability, and proof.** Name timeout/retry/degradation, span/metric, contract test, failure-injection case, and the proof command.
7. **Write a short decision note.** Context, decision, alternatives, consequences, rollout, proof. No trade-off means a slogan.
8. **Hand off.** Use `code-designer` for the implementation shape, `yazhi-code-design` for the slice plan, and `org-cross-repo-change` when the contract spans repositories.

## Scale checks

| Dimension | Check | Evidence |
|---|---|---|
| Readability | One owner, one name, one obvious request-to-response path | A new reader can trace it without a call |
| Coupling | Consumers build against a version, not an internal import | Contract fixture passes on both sides |
| Data | One authoritative store; no dual writes | Migration and rollback tested |
| Failure | Timeout, retry, and breaker paths are exercised | Failure-injection test names the behaviour |
| Observability | New I/O emits a span, metric, or log | One trace and one dashboard query |
| Performance | p95 latency, bundle size, and image budget measured | Before/after numbers in the PR |
| Rollout | Compatible version and one-command rollback | Staged check and rollback rehearsal |

## Anti-patterns

- **A new service, table, or vector engine for one feature.** It adds an owner and a migration before the second use case exists.
- **Business logic in a route or gRPC handler.** The transport becomes untestable and other surfaces cannot reuse the logic.
- **A breaking contract change without consumer order.** The producer merges and every client breaks until a follow-up lands.
- **A silent fallback that hides failure.** It turns a detectable outage into wrong data that looks healthy.
- **Global state patched in tests.** Tests become order-sensitive and stop proving the real interceptor or request path.
- **Premature abstraction.** Two implementations before one real duplication produces a layer nobody can name.
- **A design note with no trade-off or rollback.** It is a plan to hope, not a decision to review.

For the consolidated style profile see `docs/yazhi-code-style.md`; for concrete code and asset style see `code-designer`; for capability placement see `org-service-boundaries`; for contract sequencing see `org-cross-repo-change`; for the slice plan see `yazhi-code-design`; for code craft see `yazhi-code-standards`.
