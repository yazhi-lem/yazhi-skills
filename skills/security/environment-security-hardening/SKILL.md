---
name: environment-security-hardening
description: Use when provisioning or auditing an environment — a container image, a cloud account, CI/CD runners, or a dev/staging/prod config — for vulnerabilities that live outside the application code itself. Helps you catch exposed services, stale dependencies, over-broad IAM, and leaked environment variables that a code-only review never looks at.
---

Application-layer reviews (`secure-code-review`, `secure-design-patterns`) assume the environment is sound — but a perfectly reviewed codebase on a root container, with an unpatched base image, in a security group open to `0.0.0.0/0`, is compromised on day one. These vulnerabilities live in Dockerfiles, IaC, CI config, and console settings, where no code review looks.

## Environment attack surface

| Layer | What to check | Common finding |
|---|---|---|
| Container image | Base image CVEs, running user, provenance | Running as root; base image months stale; unpinned `:latest` |
| Dependencies | Known-CVE packages, transitive deps | A direct dep is fine but pulls in a vulnerable transitive one |
| Cloud/IaC config | Security groups, public buckets, IAM scope | A bucket or database publicly readable; a group open on all ports |
| CI/CD pipeline | Secret exposure in logs, runner permissions, action trust | A workflow prints an env var; a token with write access to every repo |
| Env vars / config | Plaintext env vars vs. a vault, committed `.env` | Production credentials in a filled-in `.env.example` |
| Network | Exposed ports, environment segmentation | A staging database reachable from the internet |

## Workflow

1. **Scan container images and dependencies for known CVEs before every deploy**, not just at initial setup — pin base image versions explicitly (never `:latest`) and re-scan on a schedule, since new CVEs get disclosed against images that haven't changed.
2. **Run containers as a non-root user by default.** A root-user container escape has full host access; a non-root container escape is contained to that user's limited privileges — set `USER` explicitly in every Dockerfile.
3. **Audit IAM permissions against actual usage, not what was convenient to grant.** A `*:*` service role is a standing invitation for a small compromise to become a full-account breach — tighten quarterly at minimum.
4. **Check that CI/CD secrets never appear in build logs** — a `printenv`, a verbose debug flag, or an uncaught error stack trace can leak a secret into a log that's readable by anyone with repo access, even if the secret itself is stored correctly.
5. **Verify network segmentation between dev/staging/prod.** Staging should not have production credentials, and production should not be reachable from a developer's laptop without going through the same controls a real client would.
6. **Confirm no `.env`, credentials file, or cloud config with real secrets is committed** — `secrets-management` owns rotation after a leak; this pass should catch it before it ships.
7. **Pin third-party CI actions/plugins to a commit SHA, not a mutable tag**, and review what permissions they request — a compromised or malicious update to a widely-used CI action is a real, repeatedly-exploited supply-chain vector.
8. **Set a re-scan cadence** (weekly for CVE scans, quarterly for IAM/network review) and track findings to closure — a one-time hardening pass decays the moment a new base image CVE is disclosed or a new IAM role is added ad hoc.

## Anti-patterns

- **Using `:latest` or an unpinned base image tag** — makes builds non-reproducible and means a "safe" image today can silently become vulnerable tomorrow with no code change to review.
- **Granting a CI token or service role org-wide scope** "so it doesn't break" instead of scoping to the repos it needs — the commonest way one compromised pipeline becomes a full-organization incident.
- **Treating a security group or storage bucket's default (often permissive) setting as intentional** — cloud provider defaults are frequently permissive-by-default, and inheriting them without review is an unforced error, not a considered choice.
- **Skipping re-scans after initial setup** — an environment hardened once at launch and never revisited accumulates drift (new CVEs, new IAM grants, config changes) that nobody catches until an incident.
- **Debug/verbose logging left enabled in production or CI**, printing environment variables or request bodies that may contain secrets — convenient during an outage, and a standing leak the rest of the time.

See `secure-design-patterns` for credential scoping, `secrets-management` once a credential leaks, and `security-posture-health-check` to make this a recurring audit rather than a one-time pass.
