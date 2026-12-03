---
name: startup-evidence
description: Use when a decision cites research, benchmarks, or “studies show” and you need to judge whether the evidence applies — design, sample, market, stage, and date. Helps you rank the evidence, name the transfer risk, and convert a claim into a local hypothesis instead of borrowing certainty.
---

# Startup Evidence

Startup advice is full of studies that were true somewhere else. A systematic review, an RCT, a cohort, and a founder's story are not the same evidence. This skill owns the quality of the research claim; `startup-opportunity` owns the customer evidence, and `startup-lean-learning` owns the local test.

## Workflow

1. **Classify the design.** Systematic review or meta-analysis, randomised controlled trial, cohort or panel, cross-section, case study, or anecdote. Rank the design before reading the conclusion.
2. **Check the sample and the setting.** Who was studied, in which market, at which stage, and over what window? A US venture-backed sample is not a bootstrapped Indian sample.
3. **Separate correlation from causation.** Name the plausible confounder: selection, survivorship, funding, founder quality, or timing. If the study cannot rule it out, report it as association.
4. **Check who is missing.** Failed startups, non-users, informal firms, and non-English markets are often absent. Survivorship bias turns a lucky cohort into a law.
5. **Convert the claim into a local hypothesis.** State the metric, threshold, sample, and window you will test. The study sets the prior, not the answer.
6. **Record the citation and the date.** Recheck when the market, policy, or platform changes; an undated claim becomes fiction silently.

| Evidence | Design | Transfer risk | Local test |
|---|---|---|---|
| 48-study systematic review | Review | Mixed markets and stages | Pick the row that matches your stage |
| 340-startup econometric study | Cross-section | Selection and survivorship | Test the signal in your cohort |
| Camuffo et al. RCT | Randomised trial | Training and context | Run a small hypothesis test |
| Founder anecdote | Case study | One survivor, no denominator | Treat as a hypothesis only |

## On Yazhi

- Use this when a plan cites a market report, a benchmark, or “research shows” to justify a build, price, or hire.
- The 2024 systematic review and the 2025 econometric study are useful priors; neither is a Yazhi result.
- Pair with `startup-ecosystem` for dated policy claims and `startup-lean-learning` for the local test; `technical-documentation` owns the citation and the date.

## Anti-patterns

- **One case study as law.** A survivor's story has no denominator and no failed comparison.
- **Survivorship bias.** Studying only the winners hides the base rate and the missing failures.
- **Undated claims.** A policy or market fact from 2023 may be wrong in 2026; date it or drop it.
- **Authority instead of design.** A famous founder or a large report is not a substitute for sample and method.
- **Borrowed certainty.** A study can set a prior; only a local test can settle the decision.

Map to: `startup-opportunity` (customer evidence), `startup-lean-learning` (local test), `startup-ecosystem` (dated policy), `startup-firm-drivers` (empirical drivers), `technical-documentation` (citation and date).
