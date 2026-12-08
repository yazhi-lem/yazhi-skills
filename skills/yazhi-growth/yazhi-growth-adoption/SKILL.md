---
name: yazhi-growth-adoption
description: Use when turning a first run into a habit on a low-end shared Android phone with metered data and a vernacular first-run. Reduces time-to-value instead of adding features; retention economics stay with startup-business-model.
---

# Adoption: first run to habit

A user who completes the first run has not adopted the product. Adoption is the
second and third use, on the same shared phone, on a data plan that costs money.
Design for that device, not for the demo.

## Workflow

1. **Write the first-run budget.** Time to first value, bytes downloaded, taps
   before the first useful result. If the product cannot show value inside the
   budget, it is not ready for this segment.
2. **Make the first language the user's language.** The first screen, the empty
   state, the error and the permission prompt. Route copy through
   `indic-localization`; do not ship machine Tamil as the default.
3. **Design for the shared device.** Multiple people, one phone, intermittent
   storage and a low-end CPU. Ask who owns the account before adding a profile.
4. **Make offline a first-class state.** The useful action should work with no
   network, or say exactly what will happen when it returns. A spinner is not an
   offline strategy.
5. **Choose one habit loop.** Trigger, action, reward, investment. Keep it
   honest: a notification that only asks for attention is not a loop.
6. **Measure the second run.** First-run completion is a vanity metric if the
   second run never happens. Track day-2 return, the action that predicts it,
   and the drop-off screen.

## Decision table

| Signal | Response |
|---|---|
| First run completes, second does not | Fix the handoff to the habit action |
| Second run happens, third does not | Reduce the cost of the repeat action |
| Users share one phone | Add explicit profiles, not separate installs |
| Data cost is the blocker | Offline-first or smaller payload before new features |
| Language is the blocker | Localize the workflow, not just the labels |

## Anti-patterns

- Measuring installs instead of the second run.
- A first run that downloads the model, the tutorial and the fonts before any
  value.
- Assuming one person owns a shared phone.
- Treating offline as an error state.
- Adding a feature to fix a retention problem that is really a language or
  data-cost problem.

Boundary: `startup-business-model` owns retention economics;
`indic-localization` owns language quality; `yazhi-growth-possession` owns what
happens after the user trusts the product. Next: `yazhi-growth-possession`.
