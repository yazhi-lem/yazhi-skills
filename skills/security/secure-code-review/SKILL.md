---
name: secure-code-review
description: Use when reviewing a normal pull request or diff that touches authentication, data input handling, deserialization, or dependencies — before merge, not after. Helps you systematically catch injection, broken authorization, and unsafe dependency changes; use pr-loophole-review only when a control looks bypassed and codebase-vulnerability-audit for legacy code.
---

Security review is a distinct pass from functional/style review: assume every input is hostile and every boundary a place authorization can be forgotten. Run it before merge on any diff touching input parsing, auth, serialization, external calls, or dependencies.

## Workflow

1. **Identify every external input in the diff.** Fields, query params, headers, uploads, webhook payloads, queue messages: anything your own trusted code did not generate.
2. **Trace each input to its sink.** Does it reach a SQL query, shell command, file path, template, deserializer, or another service's API? Check the table below.
3. **Verify authorization at every boundary the diff touches**, not just the outermost endpoint. Check object-level authorization (can user A reach user B's resource by ID?) as well as route-level auth.
4. **Check deserialization paths.** Does user data reach a deserializer (pickle, YAML full-load, Java native, PHP unserialize) that builds arbitrary objects? Prefer schema-validated formats.
5. **Review dependency changes.** For any new or bumped dependency, check CVEs, maintenance status, and whether the transitive tree is proportionate.
6. **Check error handling and logging.** Do error paths leak stack traces, internal paths, secrets, or upstream error text to the client or logs?
7. **Confirm output encoding matches the sink.** HTML-escape for HTML, parameterize for SQL, avoid shell entirely for commands.
8. **Score findings and gate merge** using the table below.

## Injection class checklist

| Class | Where to look | Safe pattern |
|---|---|---|
| SQL injection | Any string-built query | Parameterized queries / prepared statements only |
| Command injection | `exec`, `system`, shell-outs with user input | Avoid shell; use argument arrays, allowlist inputs |
| XSS | Template rendering, `innerHTML`, dangerouslySetInnerHTML | Context-aware output encoding, CSP, avoid raw HTML sinks |
| Path traversal | File paths built from user input | Canonicalize + allowlist base directory, reject `..` |
| Deserialization | pickle/YAML/native (un)serialize on user data | Schema-validated formats, safe-load only |
| SSRF | Server making outbound requests to user-supplied URLs | Allowlist destinations, block internal IP ranges |
| Broken object-level authz | Any `GET/PUT/DELETE /resource/:id` handler | Check ownership/permission for every ID, every time |
| Malformed body | Handlers that parse JSON then destructure | Reject null, arrays, and non-objects with 400 first |
| Prototype keys | Lookups by a user-supplied key | `Map` or `Object.hasOwn`; reject `constructor`, `__proto__` |
| Weak origin check | CSRF/same-origin guard on mutating routes | A missing `Origin` fails the check, never passes |
| Open proxy route | Route forwarding to a backend or model | Same auth, rate limit, and size caps as any route |
| Fail-open sign-in | Token or session verification | Any 5xx or network error denies access |
| Cross-tenant data | Multi-tenant queries | Filter by tenant on read, update, delete, and clear |
| Indexed admin page | Operator consoles | Keep auth and `noindex` |

## Severity gate

| Severity | Example | Action |
|---|---|---|
| Critical | Unauthenticated RCE, auth bypass, SQLi on prod data | Block merge, fix immediately |
| High | Missing object-level authz, stored XSS, known-exploited CVE in dependency | Block merge |
| Medium | Reflected XSS needing user interaction, verbose error leakage | Fix before next release |
| Low | Missing security headers, outdated but unexploited dependency | Track as backlog, fix within 30 days |

## Comment tags

Use the `yazhi-pr-comment` tags. A non-mergeable finding is a **BLOCK** with a
**JUSTIFICATION** and evidence.

## Anti-patterns

- **Reviewing only the lines changed, not the sink they feed.** A one-line diff can inject three functions downstream; trace the data flow.
- **Trusting route-level auth as sufficient.** Verify object-level authorization per resource access, not just per endpoint.
- **Calling deserialization risk "theoretical."** Treat unsafe deserializers of user data as Critical.
- **Shipping verbose errors "for debugging."** Stack traces and internal paths in prod help attackers, as does echoing upstream error text.

Design-level issues (missing trust boundary, wrong architecture) go back to `threat-modeling`. LLM/agent paths also need `llm-security-review`. Hardcoded credentials go through `secrets-management`; a suspected active exploit triggers `incident-response`.
