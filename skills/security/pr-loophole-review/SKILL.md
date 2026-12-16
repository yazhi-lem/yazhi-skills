---
name: pr-loophole-review
description: Use when reviewing a specific pull request for a deliberately or carelessly introduced security bypass — an unfamiliar contributor's PR, a "quick fix" that touches auth or validation, or any diff where something about the change feels like it's working around a control rather than through it. Helps you spot a loophole hidden in a plausible-looking diff instead of trusting that a passing test suite means the change is safe.
---

`secure-code-review` checks a diff against known vulnerability classes. This skill is narrower and adversarial: the diff might *look* like a reasonable fix but weaken or bypass an existing control — by mistake or on purpose, a recurring shape in supply-chain incidents and deadline "fast-tracked" fixes.

## Loophole shapes to check for

| Shape | Example | Why it's easy to miss |
|---|---|---|
| Widened default | `if strict: validate()` where validation used to always run | Reads as configurability, not a downgrade |
| Auth check moved/reordered | Authorization moved after a side-effecting operation | Diff looks like a refactor; the risk is in the ordering |
| New early return | `if debug_mode: return mock_response` before an auth check | Looks like test scaffolding; the reach condition may be broader than intended |
| Weakened comparison | `==` changed to a fuzzy/prefix match on a token check | Passes tests that only test the exact-match case |
| Silent exception swallowing | New `try/except: pass` wraps a formerly failing security check | An error in the check now fails open |
| Dependency swap | Pinned dependency bumped to a new major, or a similarly-named package substituted | Reviewers check app code, not the transitive tree |

## Workflow

1. **Read the diff for intent before correctness.** Ask "what would this let someone do that they couldn't before?" A loophole is code that works as written while doing something the reviewer wouldn't have approved if asked directly.
2. **Treat any change to an existing `if`/`try`/early-return around a security check as high-scrutiny**, even if the PR's stated purpose is unrelated — a "fix flaky test" PR that also adjusts an auth conditional is a mismatch worth asking about.
3. **Check whether a control became conditional.** A new flag, env check, or debug mode that can skip validation/auth is the commonest loophole shape; confirm it can never evaluate true in production.
4. **Verify exception handling fails closed.** A `try/except` around a permission check that proceeds on exception converts every future bug in that check into an authorization bypass.
5. **Diff comparison logic character by character** for token/password/signature checks — `==` vs. prefix match, or timing-safe vs. timing-unsafe comparison, both hide in a skim.
6. **For a dependency change, check what actually changed** in the dependency — new maintainers, install scripts, or network calls a version-number review never catches.
7. **Be more skeptical of unfamiliar/first-time contributors touching auth, validation, or CI** when the stated purpose (typo fix, "cleanup") doesn't match the security-relevant scope — the strongest signal in supply-chain post-mortems.
8. **Ask the author to explain the security-relevant part in their own words.** A legitimate change has a specific answer; a vague or evasive one, or a quiet withdrawal, has told you something. When in doubt, request the change be split so the security part is reviewed on its own.

## Comment tags for a security finding

Use the tags from `secure-code-review` so a bypass cannot be mistaken for a
style note:

- **BLOCK** — a control is weakened or bypassable. The review must be
  `CHANGES_REQUESTED`.
- **JUSTIFICATION** — immediately after the BLOCK: which control, which input
  reaches it, and the proof (a failing test, a concrete request, or a diff line
  that makes the check conditional).
- **QUESTION** — the diff shape is suspicious but you cannot yet name the
  control it breaks; ask before approving.
- **FOLLOW-UP** — a real hardening item outside this diff; link the issue.

If the PR's stated purpose and security scope don't match, say so in a **BLOCK** comment and ask for the security part to be split, rather than approving the bundle.

## Anti-patterns

- **Approving because tests pass** — tests cover behavior someone thought to forbid; a loophole is the behavior nobody wrote a test for.
- **Reviewing only the diff-stat summary** — a three-line security change hidden in a 400-line "refactor" is a known technique for getting past skimmers.
- **Trusting a lockfile version bump** — the risk lives in the dependency's new code, not the version string.
- **Treating "just a debug flag" as low-risk** — the question is whether it's reachable in production and what it disables.
- **Skipping scrutiny for first-time contributors out of politeness** — the bar is the diff's security scope; ask the clarifying question.

Cross-reference `secure-code-review` for the per-PR vulnerability-class checklist, `codebase-vulnerability-audit` for finding this issue after merge, and `secure-design-patterns` for chokepoint/fail-safe patterns that make a loophole harder to introduce.
