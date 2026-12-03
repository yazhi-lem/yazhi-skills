---
name: startup-business-model
description: Use when designing or revising how the company creates, delivers, and captures value — payer, pricing, channels, cost to serve, and payback. Helps you test one model with unit economics before scaling a machine that cannot pay for itself.
---

# Startup Business Model

A business model is a claim about how value is created, delivered, and captured. Business-model innovation is a real pillar, but most “new models” are a pricing page and a hope. This skill owns the model and its unit economics; `startup-opportunity` owns whether the customer and pain are real, and `startup-lean-learning` owns the experiment that tests the model.

## Workflow

1. **Write the model on one page.** Value creation (what job is done), delivery (how the customer gets it), and capture (who pays and for what). If one block is blank, the model is incomplete.
2. **Name the payer and the user separately.** If they differ, verify both get value. “The user loves it, the payer will not pay” is a failed model, not a marketing problem.
3. **Set unit economics with one number per row.** Price, variable cost to serve, gross margin, acquisition cost, and payback period. Use the current channel and the current cost, not the scale fantasy.
4. **Choose one channel that already has the customer.** A channel is a place the customer already is: a community, a partner, a marketplace, or a direct list. Do not launch three channels to avoid choosing one.
5. **Test one price and one channel.** Run a real offer, a real invoice, or a real renewal. Record conversion, revenue, and cost to serve. A discount is a test only if you record the full price and the margin.
6. **Scale only after payback.** Default rule: the model must pay back acquisition cost within 12 months, or the payer must prepay. Kill or redesign a model that needs infinite growth to break even.

| Block | Question | Pass signal |
|---|---|---|
| Creation | What job is done, better than the alternative? | Customer repeats the use |
| Delivery | How does it reach the customer? | One channel converts |
| Capture | Who pays, for what unit, at what price? | Paid invoice, not intent |
| Economics | What is margin and payback? | Payback under 12 months |
| Retention | Why does the customer stay? | Renewal or repeat use |

## On Yazhi

- Use this before a pricing change, a new deployment model, or a “free tier” decision.
- Sovereign and local-first delivery changes cost to serve: count hosting, support, and update time, not just the model call.
- Pair with `startup-resource-advantage` to check whether the capture layer is owned or rented; pair with the budget review in `yazhi-ops`.

## Anti-patterns

- **Free first, no payer later.** A free tier without a named payer and a conversion date is a donation with a roadmap.
- **User equals payer assumption.** Community love does not pay salaries; verify the budget owner.
- **Scaling before unit economics.** More volume on a negative-margin model only makes the loss larger.
- **Hidden cost to serve.** Support, hosting, updates, and compliance are part of the model, not overhead outside it.
- **Three channels at once.** It hides which one works and multiplies the cost of learning.

Map to: `startup-opportunity` (customer and pain), `startup-lean-learning` (model tests), `startup-resource-advantage` (capture layer), `yazhi-ops` (budget), `org-ethos` (sovereign rules).
