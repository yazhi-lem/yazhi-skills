---
name: yazhi-local-stack
description: Use when something that should be running on this machine is not — a model server, a dashboard, a forge, a 3D bridge — or when you need to know what the box is actually hosting before you start work. Turns "is it up?" into a named unit, its state, its last log line, and the single command that brings it back.
---

"Run it again" is not a diagnosis. A development box hosts timers, services, containers, a crontab, and a handful of long-lived processes started by hand; each fails in a way only its own log explains. Check the surface, not the port: a socket stays open after the worker behind it died, so the thing answers 500 to everything and still looks alive.

## Surfaces to check, in order

| Surface | Look at | Healthy signal |
|---|---|---|
| User timers | Timer list for the user manager | Next and last run both populated, and last run matches the schedule rather than three days ago |
| User services | Status of the unit | Active and running, restart count near zero |
| Containers | Container list and the last twenty log lines | Up longer than your session, no restart loop |
| Scheduled jobs | The user crontab and the log it appends to | The log's last timestamp matches the schedule |
| Bare processes | Listening sockets, then the owning pid and its command line | Started deliberately, with a log file you can read |

## Workflow

1. **Name the symptom, not the fix.** "The dashboard is down" and "the dashboard answers 500" are different bugs; write down which one you are chasing before touching anything.
2. **Enumerate before acting.** List user timers, user services, containers, and the crontab. Three commands, ten seconds, and it tells you whether the thing is even registered.
3. **Read the failure timestamp first.** For a timer, the last run and the unit's exit status; for a service, the last ten log lines; for a container, its restart count. A clean exit is not a failure, and a oneshot that ended in success is not "running".
4. **Check the thing behind the port.** A health endpoint answering "not configured" is a configuration fault, not a down service. Distinguish not-started from started-with-no-key before restarting anything.
5. **Prefer the supervisor to the process.** If a unit exists, restart the unit. Killing by name leaves the service manager believing the job is up and guarantees the next failure is silent.
6. **Record the fix as a unit, not a memory.** Anything you start by hand twice becomes a service or a timer, with a restart policy or persistence, and lands in the repository that owns it.
7. **Log where the next session will look.** One line in the plan or the shared memory: what was down, what fixed it, and what would catch it again.
8. **Never leave a debug process running.** A model server left on a port from a night of testing is why the next run picks the wrong one and reports nonsense.

## Anti-patterns

- **Restarting before reading the log.** The second failure looks identical to the first, and you have destroyed the evidence.
- **Assuming a listening port is health.** The socket accepts connections after the worker behind it died; only the log and a real request say otherwise.
- **Enabling a timer without persistence.** A window missed while the machine slept is silently skipped, and the job looks like it never existed.
- **Killing by name.** It reaches unrelated processes and teaches the service manager nothing; stop the unit instead.
- **Fixing it in the shell and not in the repository.** A hand-started service is gone at the next reboot, and nobody learns it was needed.

Pair with `deployment-runbook` for a client box, `yazhi-ops` for the cadence these timers serve, and `model-monitoring` for what the model server should be reporting.
