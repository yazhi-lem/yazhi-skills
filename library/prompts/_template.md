# <id>

| Field | Value |
|---|---|
| Version | 1 |
| Status | draft / tested |
| Owner | <name or role> |
| Pairs with | `<skill-name>`, `<skill-name>` |
| Eval case | `<case id or fixture path>` |

## Use when

One sentence: the situation that should trigger this prompt, and the situation
that should not.

## Template

```text
<copy-paste block with <slots> in angle brackets>
```

## Slots

| Slot | Accepts | Bad default |
|---|---|---|
| `<slot>` | <what to paste> | <what to never leave here> |

## Output contract

- A correct result contains: <fields, citation, diff, row schema>.
- A refusal contains: <the exact refusal shape, in the caller's language>.
- The prompt fails if: <one checkable condition>.

## Failure cases

| Case | Input | Expected |
|---|---|---|
| Typical | <one-line description> | <pass condition> |
| Edge | <one-line description> | <pass condition> |
| Malformed / out of scope | <one-line description> | <refusal or stop> |

## Provenance

Where the first sample came from (issue, session, eval run) and what was
redacted.

## Changelog

| Version | Date | Change | Eval delta |
|---|---|---|---|
| 1 | YYYY-MM-DD | First shape | <case that moved> |
