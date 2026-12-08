---
name: yazhi-growth-india-entry
description: Use when choosing the first Indian segment, district, school or institution to enter. Picks a beachhead that fits the product's language readiness, price-to-wallet and sovereign defaults; the market sizing and business-model theory stay with startup-opportunity and startup-business-model.
---

# Enter India through one beachhead

India is not one market. A launch that works in a Chennai school may fail in a
Coimbatore cooperative or a Mumbai enterprise for reasons that have nothing to
do with the product. Pick **one** entry point and make the evidence specific.

## Workflow

1. **Pass the purpose gate first.** Run `yazhi-purpose-gate`: sovereign,
   Tamil-native, open-by-default. A segment that needs a foreign model or a
   closed data path is not a beachhead, it is a different product.
2. **Name the decision.** Are you choosing a district, a language community, a
   school chain, a cooperative, or one enterprise? Different evidence, same
   question: who feels the pain first and can say yes?
3. **Score candidates on evidence, not size.**

   | Criterion | Evidence to ask for |
   |---|---|
   | Pain is real | A named workflow that is slow, costly, or unsafe today |
   | Language fit | The product is usable in the user's first language, not translated at the end |
   | Price-to-wallet | A price the buyer already pays for something comparable |
   | Distribution | One partner, association, or channel that can reach the segment |
   | Sovereignty | Data can stay local and the model route is acceptable |
   | Reference value | One credible customer the next segment will recognise |

4. **Pick the smallest viable beachhead.** One district or one institution is
   enough if it produces a reference, a repeatable onboarding, and a measured
   outcome. Do not start with "Tamil Nadu" as a whole.
5. **Set the entry test.** A dated hypothesis, the number of users or
   institutions, the outcome, and the kill condition. Hand the execution to
   `yazhi-growth-adoption`; keep market sizing with `startup-opportunity`.
6. **Record the source for every India-specific claim.** A number without a
   date and a source is an opinion; mark it `verified YYYY-MM-DD`.

## Decision table

| Situation | Choose |
|---|---|
| Strong language fit, weak distribution | One partner-led institution, not a district |
| Strong distribution, weak language fit | Delay; run `indic-localization` first |
| Buyer is an institution | Institution pilot with a named owner and exit test |
| Buyer is an individual | A price-to-wallet test before any campaign |
| Data cannot leave the site | Local/air-gapped route; see `airgapped-llm-deployment` |

## Anti-patterns

- Choosing a segment because it is large, not because it can say yes.
- Treating "Tier 2/3" as a customer description; name the institution or the
  workflow.
- Translating the UI after the pilot instead of before the first run.
- Quoting a market-size number without a dated source.
- Expanding to a second segment before the first has a reference and a
  measured outcome.

Boundary: `startup-opportunity` and `startup-business-model` own the theory of
the opportunity and the economics; `positioning-and-messaging` owns the message;
`yazhi-growth-adoption` owns the first-run experience after the segment is
chosen. Next: `yazhi-growth-adoption`.
