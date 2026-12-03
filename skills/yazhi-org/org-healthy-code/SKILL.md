---
name: org-healthy-code
description: Use when writing or reviewing code and the change risks becoming unreviewable — a 2,000-line diff, a silent fallback, a test that asserts nothing, or a shortcut that sends data to a foreign API. Helps you keep diffs small, local-first, and honest so the 48-hour review gate actually works.
---

The review gate is a second human within 48 hours, and it only works if the diff is reviewable. Healthy code here means four things: small enough to read, local-first by default, tested with assertions that can fail, and honest about what it does not do. `org-ethos` owns the values; this skill owns the code-level practice.

## The four habits

| Habit | Concrete default | Failure it prevents |
|---|---|---|
| Small diffs | ≤400 changed lines per PR; split by layer, not by file | Reviewers approve by skimming and miss the real change |
| Local-first | No network call on the default path; opt-in behind a flag | தற்சார்பு breach from a "convenience" API |
| Honest tests | Every test asserts a value; the overfit/sanity gate runs before long jobs | Green CI on a wiring bug that burns hours |
| Explicit failure | Raise with a typed error; never a bare `except: pass` | Silent fallback that hides data loss |

## Workflow

1. **Read the repo's own conventions first** — `CONTRIBUTING.md`, `CONTEXT.md`, and the language or framework docs. Test naming and collection patterns differ by repo: read the test configuration before assuming a new test runs, and match the convention so the suite stays navigable.
2. **Split the change by layer before writing it.** One PR for the contract, one for the implementation, one for the wiring. A 2,000-line PR that mixes all three cannot be reviewed in 48 hours and will be rubber-stamped.
3. **Keep the default path offline.** Add any network or model call behind an explicit flag with a documented fallback. If a feature cannot work offline, say so in the PR instead of quietly calling a foreign endpoint.
4. **Write the failing test first, then make it pass.** A test that asserts nothing, or asserts only that no exception was raised, is worse than no test — it certifies the bug. For long jobs, run the repo's smallest sanity gate before the full run.
5. **Fail loudly and specifically.** Raise a typed error with the offending value; a swallowed exception in an ingestion pipeline looks like success and loses data.
6. **Check the boundary you are touching.** If the change crosses a repo contract, read `org-cross-repo-change` first; if it adds a capability, confirm the owner with `org-service-boundaries`.
7. **Leave the code easier to change than you found it** — run the `yazhi-code-shredder` pass on the file you touched, but do not bundle unrelated refactors into the same PR; that is what makes a small diff look large.

## Anti-patterns

- **The "temporary" network call.** A foreign API key added "just for the demo" is a தற்சார்பு breach with a production path; it survives because nobody owns removing it.
- **A test that only checks for no exception.** Certifies broken behavior and blocks the next person from finding the real bug.
- **`except Exception: pass` in a pipeline.** Turns a data-loss bug into a green run; the corpus quietly loses rows.
- **Mixing a refactor with a behavior change.** Reviewer cannot tell which line changed behavior, so the 48-hour gate becomes a formality.
- **A config key nothing reads.** A timeout or cache size declared in YAML but read by no code documents a behaviour that does not exist; delete it or wire it.
- **A second hand-maintained copy of a list.** Registration, tool lists, and export sets belong in one derived list; the copy is the one that drifts while the tests stay green.
- **Assuming a test file is collected without checking the pattern.** A repo with a narrower test-discovery pattern will silently skip a correctly-written test; read the config before debugging a green suite that proves nothing.
- **Training on a GPU-only config on a CPU box.** The nano CPU config and the default configs are not interchangeable; the run fails hours in or produces garbage.

Follow `org-ethos` for the அறம் gates; `org-impactful-change` for the PR that carries this code; `org-cross-repo-change` for contract changes; `org-service-boundaries` for where a capability belongs; `llm-security-review` for model-facing risk.
