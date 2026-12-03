---
name: yazhi-code-test
description: Use when a code change needs proof before it can be trusted — a new unit, contract, integration, or end-to-end test, or a suite that flakes or lies. Helps you write a check that fails on the bug, assert real values, and keep the run fast; an unknown-cause failure belongs to yazhi-code-debug and agent behavior to yazhi-code-eval.
---

# Prove Behavior with Tests

A test earns its runtime only if it can fail for the bug you are fixing and pass for the behavior you intend. This skill owns the test layer for ordinary code: the cheapest rung that observes the outcome, an assertion that can fail, and a fast, honest suite. The honest-tests habit stays in `org-healthy-code`; this is the procedure.

## The proof ladder

| Rung | Proves | Typical runtime | Use when |
|---|---|---|---|
| Unit | One function's contract, including its error path | under 100 ms | The logic can be called directly |
| Contract | Producer and consumer agree on a shape | under 1 s | API, event, config, or schema boundary |
| Integration | Real components cooperate — database, queue, filesystem | under 30 s | Wiring, transactions, migrations |
| End-to-end | The user-visible flow works | under 5 min | Release path, or a bug not reproducible lower |

Default to the lowest rung that can see the outcome. An end-to-end test for pure branching logic buys flake, not proof.

## Workflow

1. **Name the behavior and the failure it would catch.** Write one sentence: "If <X> regresses, this test fails." If X cannot be named, it is a demo.
2. **Write the failing check first, and watch it fail.** Confirm the failure is the expected one; a test that passes on its first run has not been shown to test anything.
3. **Assert a value, not an absence.** Check the returned record, emitted event, stored row, exit code, or visible string. "No exception raised" certifies that the broken path ran.
4. **Cover the error path in the same slice.** Invalid input, timeout, and empty result sit beside the happy path; an error path first exercised in production is untested.
5. **Remove time, order, and randomness.** No `sleep`: poll with a bounded timeout (5 s, 100 ms interval). Seed random data, sort before comparing, and give each test its own row or temp directory.
6. **Run the owning test, then the declared suite.** Record the exact command and result in `yazhi-code-handoff`. If a test is not collected because it misses the repo's naming pattern, fix that before trusting a green suite.
7. **Quarantine a flake same day; fix or delete it within a week.** A test retried until green trains reviewers to ignore red. Record the quarantine with an owner and a date.

## Test defaults

| Decision | Default | Reason |
|---|---|---|
| Mocking | Mock at the process boundary — network, clock, filesystem — never private internals | Internal mocks assert structure and break on refactor |
| Coverage | Name the changed lines covered, not a global percentage gate | A total target rewards trivial tests and hides new untested branches |
| Speed budget | Unit suite under 10 s, PR suite under 10 min | A slow suite invites skipped local runs |
| Failure proof | Revert the fix and confirm the new test fails | Otherwise it may pass for the wrong reason |

## Anti-patterns

- **A test that only asserts no exception.** It certifies the broken path executed, blocks the next person from finding the bug, and is worse than no test.
- **Testing the mock, not the code.** Asserting a stub was called proves wiring, not behavior; the assertion should survive replacing the stub with the real boundary.
- **Retrying until green.** Hides a real race and teaches everyone to re-run instead of read the failure.
- **Chasing 100% coverage.** Coverage measures lines executed, not behavior; a high number over assertion-free tests is a false guarantee.
- **Writing the test after the fix from memory.** It documents what the code now does, including any wrong assumption the fix introduced.

Map to: `org-healthy-code` (honest tests, small diffs), `yazhi-code-debug` (unknown-cause failures), `yazhi-code-design` (the proof named before code), `yazhi-code-standards` (test naming and error style), `yazhi-code-handoff` (named checks in the PR), `yazhi-code-eval` (when an agent is under test), `llm-evaluation` (when the output is model text).
