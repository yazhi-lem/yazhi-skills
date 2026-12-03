---
name: startup-lean-learning
description: Use when a plan is a set of untested assumptions and progress needs validated learning — hypothesis, MVP, falsifiable metric, sample, and a pivot-or-persevere decision. Helps you run the smallest honest experiment instead of shipping features and calling the result traction.
---

# Startup Lean Learning

Lean startup treats the business model as a hypothesis and progress as validated learning. The stronger version is Camuffo's scientific approach: write explicit hypotheses, test them rigorously, and let the result change the plan faster. This skill owns the experiment loop; `startup-opportunity` owns the customer and pain, and `startup-business-model` owns the model being tested.

## Workflow

1. **Write the riskiest assumption as a falsifiable hypothesis.** “If `<customer>` has `<pain>`, then `<action>` will produce `<metric>` above `<threshold>` within `<window>`.” One assumption per experiment.
2. **Define the metric, threshold, and sample before building.** Name the denominator, the observation window, and the minimum n. A metric chosen after the result is a story, not a test.
3. **Build the smallest MVP that can falsify it.** Concierge, landing page, manual workflow, or a thin slice. The MVP must be able to fail; if every outcome counts as success, it is a demo.
4. **Run the experiment and keep the raw record.** Record who, when, what happened, and the full denominator. Do not delete the outliers or stop early because the trend looks good.
5. **Decide pivot, persevere, or stop.** A pivot changes one assumption, not the whole identity. A persevere repeats with more sample or a higher threshold. A stop is a valid outcome with a dated note.
6. **Update the model and the next risk.** Feed the result into `startup-business-model` or `startup-opportunity`; choose the next riskiest assumption rather than polishing the last prototype.

| Assumption | Test | Threshold | Decision |
|---|---|---|---|
| Customers will pay | Real invoice at full price | 5 paid in 30 days | Persevere or reprice |
| The pain is frequent | Usage over 2 weeks | 3 uses per active user | Pivot segment |
| The channel converts | One community offer | 10% to qualified call | Expand or change |
| Cost to serve is viable | Manual delivery for 10 users | Margin above 40% | Automate or stop |

## On Yazhi

- Use this for product bets, corpus quality claims, pricing tests, and internal process changes.
- Pair with `startup-evidence` for the study behind the hypothesis; a citation is an input, not a result.
- Record the experiment in the repo or the operating note so the next session does not rerun it from memory.

## Anti-patterns

- **Vanity metrics.** Sign-ups, page views, and model calls are not validated learning unless they connect to the hypothesis and a threshold.
- **MVP without falsification.** A prototype that cannot fail teaches nothing; it only consumes the runway.
- **Moving the goalposts.** Changing the metric or threshold after seeing the data turns a test into a rationalization.
- **No sample size.** Three friendly users are a conversation, not evidence; say so and keep testing.
- **Pivoting everything at once.** A pivot should change one assumption so the next result is attributable.

Map to: `startup-opportunity` (customer and pain), `startup-business-model` (the model), `startup-evidence` (research quality), `startup-effectuation` (loss ceiling), `org-healthy-code` (honest tests).
