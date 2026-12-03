---
name: secure-design-patterns
description: Use when designing a module, service, or API's internal structure — choosing how auth checks, input validation, and privilege boundaries are arranged in code — after threat modeling has named the risks but before implementation starts. Helps you pick concrete, proven design patterns instead of ad hoc placement of security checks that later drift out of sync with the code they're meant to protect.
---

`threat-modeling` tells you *what* can go wrong and *which* boundaries matter; this skill is *how to structure code* so the mitigation holds once five other engineers have touched the file. Most breaches trace back not to an exotic exploit but to a check that existed once, in one place, and got bypassed by a new code path nobody wired in — a design failure, not a missing feature.

## Pattern selection by concern

| Concern | Pattern | What it prevents |
|---|---|---|
| Authorization checked in multiple places | Complete mediation — one chokepoint every request passes through | A new route/handler that forgets to call the auth check |
| Broad default access | Fail-safe defaults — deny unless explicitly allowed | A missing permission entry silently granting access instead of blocking it |
| One compromised component exposes everything | Defense in depth — redundant, independent layers (network, app, data) | A single control failure becoming a full breach |
| Overprivileged services/users | Least privilege — grant only what's needed, scoped and time-boxed | Lateral movement after a single credential or service is compromised |
| Security logic mixed into business logic | Separation of concerns — auth/validation as middleware or a dedicated layer, not inline | Security checks silently skipped when business logic is refactored |
| Hidden bypass paths | No security through obscurity — assume the design is known | Relying on an attacker not finding an unlisted endpoint |

## Workflow

1. **Start from the threat model's trust boundaries**, not from a blank page — each boundary crossing (client→API, service→service, user→admin) needs an explicit, named enforcement point before you write the handler.
2. **Put every authorization check behind one chokepoint per boundary** (middleware, decorator, gateway policy) rather than repeating `if user.role == 'admin'` inline — a chokepoint is auditable in one place; scattered checks need re-verifying at every call site.
3. **Default new routes, fields, and feature flags to denied/off/private**, and require an explicit opt-in to expose them — a forgotten `public: true` is far more common, and far more dangerous, than a forgotten `public: false`.
4. **Validate at the trust boundary, not deep in business logic.** Input from an untrusted caller (HTTP body, queue payload, file upload) is validated at the entry point, so code three calls deep can trust its inputs — otherwise the strategy has failed.
5. **Scope every service credential and API key to the minimum it needs**, time-boxed where the platform supports it (short-lived tokens over long-lived keys) — cross-reference `secrets-management` for the storage/rotation half of this.
6. **Never rely on an endpoint being "unlisted" as its control** — if the only thing stopping access is that nobody has found it, add a real check before shipping.
7. **Write the negative test alongside the feature**: a test that asserts the unauthorized path is rejected, not just that the authorized path succeeds — a suite with only happy-path coverage won't catch a chokepoint bypass introduced later.
8. **Re-review the design when a new code path is added to an existing boundary** (a new admin route, a new webhook receiver) — confirm it routes through the existing chokepoint rather than reimplementing its own check.

## Anti-patterns

- **Copy-pasting an authorization check into a new handler** instead of routing through the chokepoint — works today, drifts out of sync the next time the logic changes in one place only.
- **Defaulting a new feature flag, field, or route to public/enabled** "to make development easier," planning to lock it down before ship — a step skipped under deadline pressure more often than remembered.
- **Validating input in the client only** — client-side validation is a UX nicety, not a boundary; the client is never trusted.
- **Granting a service account broad admin-equivalent scope** "for now" because scoping takes setup time — the commonest cause of a small compromise becoming a full-environment breach.
- **Treating an obscure URL or unlinked admin panel as protected** — obscurity buys time against casual discovery, not a targeted attacker or scanner.

See `threat-modeling` for which boundaries need these patterns, `secure-code-review` for whether a diff implements them, and `secrets-management` for the credential-scoping half of least privilege.
