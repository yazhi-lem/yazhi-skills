---
name: startup-bricolage
description: Use when the plan assumes resources the team does not have — money, people, data, infrastructure, or permissions — and the work still has to move. Helps you recombine the resources at hand into a working capability, prove it cheaply, and retire the workaround before it becomes permanent debt.
---

# Startup Bricolage

Baker and Nelson showed that resource-poor ventures survive by refusing the resource constraint: they recombine cheap, overlooked, or at-hand materials into new solutions. Bricolage is not improvisation without discipline. It is a deliberate constraint-fit move that still needs a test, a debt note, and a replacement plan. `startup-resource-advantage` owns what becomes defensible; this skill owns the path when the ideal resource is unavailable.

## Workflow

1. **Inventory what is actually at hand.** Code, data, people, relationships, hardware, licences, and spare time. Include the unglamorous assets: a local community, an existing distribution list, a manual process, a spreadsheet.
2. **Reframe the problem to fit the means.** Ask “what valuable outcome can these assets produce now?” before “what do we need to buy?” The reframed problem must still serve the same customer job.
3. **Recombine two assets into one capability.** Pair a dataset with a UI, a community with a service, or a script with a manual review step. Name the combination and the customer job it serves.
4. **Build the cheapest working version.** Use the repo, tool, or channel already present. No new dependency, no new vendor, no new hire for the first proof unless the test is impossible otherwise.
5. **Test the workaround against the real job.** Run it with a real user or a real dataset. Record where it breaks and the volume at which it breaks.
6. **Keep or replace with a dated plan.** If the workaround survives, keep it and record the debt: owner, limit, and replacement trigger. If it fails, stop; do not polish a dead end.

| Constraint | At-hand asset | Recombination | First test |
|---|---|---|---|
| No corpus | Public texts plus a small manual set | Curate 500 examples by hand | 10 queries answered |
| No infra | A laptop and a local script | Run a batch overnight | One end-to-end output |
| No sales team | Founder network and a community | Concierge onboarding | 5 paid users |
| No design system | Existing tokens and one page | Reuse the shell | One usable flow |

## On Yazhi

- This is the default mode for sovereign, local-first work: local dictionaries, existing repos, a laptop, and a manual step beat a foreign API and a new vendor.
- Pair with `startup-effectuation` to cap the downside; pair with `startup-resource-advantage` before calling the workaround a moat.
- Record the debt in the repo's own docs, not in a private note. `org-healthy-code` still applies.

## Anti-patterns

- **New dependency as the first move.** A vendor, licence, or hire is the most expensive way to test whether the problem is real.
- **Waiting for funding.** The resource constraint is the design input; a round is not a plan.
- **Copying the funded playbook.** A well-funded competitor's process assumes resources you do not have.
- **Permanent hack with no debt note.** A workaround without an owner, limit, and replacement trigger becomes the architecture.
- **Bricolage as an excuse for no test.** Recombining assets is only useful when the result is tried against the real job.

Map to: `startup-effectuation` (affordable loss), `startup-resource-advantage` (what to own), `startup-lean-learning` (the test), `org-healthy-code` (debt and diffs), `org-service-boundaries` (where the capability lives).
