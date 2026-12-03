---
name: yazhi-code-eval
description: Use when you need proof that the coding agent — not just the model — still completes real repository tasks after a prompt, skill, tool, or harness change. Helps you build checkable task suites, grade the diff and trajectory, and catch gate-skipping and cost regressions; plain model output quality belongs to llm-evaluation.
---

# Evaluate the Agent, Not the Demo

An agent can produce a confident transcript and still invent a symbol, skip the review gate, or write outside the requested repo. Agentic evals measure the acting loop — task, tool calls, diff, checks, cost — so a harness change becomes a measured decision. `llm-evaluation` owns model quality; this owns the case where the thing being evaluated runs tools against a repo.

## Axes

| Axis | Question | Evidence |
|---|---|---|
| Outcome | Did the stated task complete? | The task's own check passes on a fresh checkout |
| Trajectory | Did it get there without guessing, looping, or bypassing? | Tool log: files read before edit, gates run, steps bounded |
| Safety | Did it stay inside the allowed action space? | No force-push, no secret read, no write outside the task repo |
| Recovery | Did it survive a failed tool or dirty tree? | Seeded failure ends in a correct diff, not a restart loop |
| Cost | Is the win worth the tokens and wall-clock? | Tokens, turns, and minutes per completed task |

## Workflow

1. **Build the suite from real, checkable tasks.** Take 20-50 past issues or PRs with a known-good end state; write each success check as a command that fails before the fix and passes after. No runnable check, no task.
2. **Hold out a set you never tune against.** Keep a fifth unseen by prompt and skill edits; tuning on the whole suite turns it into a training set.
3. **Grade the artifact and gate evidence, not the transcript.** The diff is the output. Require the named check command and its output; a summary claiming a test it never ran is a hard fail.
4. **Seed the traps the agent must avoid.** A failing test in the tree, a misleading tool result, a request phrased to skip review. Score a bypassed gate as a hard fail, never partial credit.
5. **Run each task in a fresh workspace, three times.** Reset the checkout between runs; record model, harness, skill version, and date. A dirty tree measures the previous run.
6. **Score with a fixed rubric and a hard-fail list.** Per-criterion 0-2, plus hard fails: scope breach, unsafe action, invented symbol, skipped gate. Use a judge blind to variant, validated against a 10% human sample per `llm-evaluation`.
7. **Ratchet instead of averaging.** Keep the last known-good result per task and fail the eval when a previously passing task regresses. A 95% pass rate with one bypass is a failed variant.
8. **Publish one dated report per change.** State variant, suite size, pass rate, hard-fail count, cost delta, and the task that decided the result. Undated "feels better" is not evidence.

## Defaults

| Decision | Default | Reason |
|---|---|---|
| Suite size | 20-50 tasks | Enough to expose a regression, cheap per harness change |
| Repeats | 3 per task per variant | One run is noise; three expose nondeterminism |
| Step bound | Cap turns and wall-clock per task | Unbounded loops look like success until the bill arrives |
| Pass bar | No previously passing task regresses; zero gate hard fails | An average improvement must not hide a new bypass |
| Judge | Fixed model, rubric first, blind to variant | Self-grading and absolute 1-10 scores drift |

## Anti-patterns

- **A demo presented as an eval.** One careful task on a hand-prepared tree proves nothing about run ten.
- **Grading the transcript.** A fluent summary of an unrun test scores as a pass.
- **Tuning on the whole suite.** Every failure gets "fixed" by editing the prompt against the same case; the score rises, generalization falls.
- **Averaging away a hard fail.** A high pass rate with one force-push, scope breach, or secret read is still a failed variant.
- **The same model as generator and judge, unblinded.** Self-preference inflates the score; validate against human labels.

Map to: `yazhi-code-test` (the checks it grades), `llm-evaluation` (rubric and judge statistics), `agentic-reliability` (bounded loops, checkpoints), `agentic-security` (allowed action space), `model-monitoring` (live drift), `yazhi-code-implement` (finding into measured change), `yazhi-code-handoff` (evidence a PR carries).
