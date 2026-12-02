---
name: agent-platform-hardening
description: Use when an agent framework already works in tests and demos and you now have to operate it — registering agents, wiring config, exposing it over a real transport, or auditing why a well-built framework still feels like a demo. Helps you close the seams (registry, config, provenance, fallback, eval) that a framework's own test suite never covers.
---

A framework's tests prove the framework, not the platform: registration, config keys, the transport contract, the fallback, and the answer's provenance all sit outside what a unit test on one agent can see. The classic tell is a health endpoint that says `not_implemented` for the component the service depends on. This skill owns those seams; `agentic-reliability` owns one agent's runtime loop and `agentic-security` owns the trust boundary.

## The seven seams

| Seam | The check that closes it |
|---|---|
| Registration | Adding an agent is a config entry plus a package — no import line, no second list |
| Config | Every declared key is read by something, or it is deleted |
| Transport | The RPC carries every input the product promises (language, tenant, deadline) |
| Orchestration | One path per concern; two stacks with different prompts is a bug, not a style |
| Provenance | A result says which backend answered and whether it degraded |
| Fallback | One philosophy — degrade honestly or fail loudly — not three in one repo |
| Evaluation | A golden set per agent, run on every prompt and model change |

## Workflow

1. **Trace one real request end to end before reading the framework.** Follow the handler into the pipeline and write down every branch. The gap is usually the branch the framework does not own.
2. **Derive, don't enumerate.** Agent registration, tool lists, and serialisation sets are derived from the single config file. Every hand-maintained copy of that list is a future drift; delete the copy rather than testing it.
3. **Delete inert config.** Grep each declared key for a reader. A `cache_ttl_seconds` that nothing reads is worse than absent: it documents a cache that does not exist and reviewers stop looking.
4. **Make provenance part of the result contract.** Every response carries the backend that answered (`adapter/model`) and a degraded flag. If the framework can silently substitute a fixture, the type must say so, and one test must assert a completed run did not come from a fixture.
5. **Pick one fallback philosophy and enforce it.** Silent degradation, raising `InferenceError`, and routing to a hosted API are three different products. Silent degradation is the dangerous one: a fixture echoing the prompt back looks like a plausible answer at a skim.
6. **Close the transport contract before the feature.** If the product promises a language, a tenant, or a deadline, the request type carries it, the handler validates and mirrors it into context, and a test at the transport boundary proves it — otherwise a surface that already sends it is silently ignored.
7. **Audit against `origin/main` in a throwaway worktree.** Auditing a stale branch produces findings that were fixed a hundred commits ago and wastes a reviewer's afternoon. Record the commit you audited next to every claim.
8. **Grow the golden set with each incident.** Take the prompt that broke, label the expected behaviour, add it. A closed "eval added" ticket is not evidence — grep for the cases before trusting it.
9. **Update the doc that describes the program.** An architecture doc listing postures or agents that no longer exist is a defect as serious as a wrong test.

## Anti-patterns

- **A "most important directory" README pointing at an empty package.** It sends every future engineer into a trap; delete the paragraph or fill the directory.
- **Three orchestration paths with different prompts and token accounting.** Nobody can say which behaviour a customer experiences.
- **A fixture reachable from a user-facing surface.** It returns the truncated prompt in the right language and tone — passes a skim, fails as an answer.
- **A second copy of the agent or tool list.** It has already drifted once; convention-based registration removes the class.
- **Auditing last week's branch.** Findings that are already fixed cost review time and credibility; always name the commit.
- **A capability promised by the product and absent from the wire type.** The surface that needed it starts sending a context field nobody reads.

Follow `agentic-reliability` for retries and idempotency, `agentic-security` for prompt injection and tool privilege, `llm-evaluation` for the golden set, `api-design` for the transport contract, and `org-healthy-code` for the reviewable diff.
