# Verification record

Local checks were run on Debian Linux with Python 3 and Git. Ubuntu EC2 compatibility is a design target. No live EC2 or cloud account was used. The first 100 console checks use deterministic resource models. The 30 new incidents use a separate local pipeline runner. A console pass does not establish that the extended integration works.

| Scope | Result | Evidence exercised |
|---|---|---|
| 100 console incidents | Passed | Each healthy setup, verification, injection, rejection of the broken state, documented repair, successful verification, reset to fault and cleanup |
| 30 local CI/CD incidents, 101–130 | Passed locally | Healthy setup, failed run, documented repair, repeat verification, reset, rejection and cleanup. See [CICD.md](CICD.md) for the distinction between local execution and simulations. |
| 10 Linux exercises | Passed | Working baseline, fault and repair checks, cleanup, short-lived processes or filesystem fixtures |
| 28 AWS-style replays | Passed locally | Healthy and broken requests, fixture recovery, reset and cleanup against loopback only |
| 17 SRE replays | Passed locally | Fault detection, known-good runbook restoration, verification, reset and cleanup |
| 5 SQLite exercises | Passed | Connection counts, query plan, statistics, page limit and selective restore, including reset and cleanup |
| Bonus Git incident | Passed | Commit, policy rejection, targeted revert, retained later change, reset and cleanup |
| 10 Compose exercises including 76–77 | Runtime untested | JSON generated for healthy and broken variants. No image pulls, service start, dashboard or container verification |
| 20 kind exercises | Runtime untested | Offline object and chart template generation only. No Kubernetes API, scheduling or Helm validation |
| 10 Terraform exercises | Runtime untested | Python fixture generation and basic text checks only. No HCL validation or plan execution |
| Jenkins and GitHub Actions | Hosted runners untested | The local test scripts are included. Controller, runner permissions and workflow execution remain unverified |

## Reproduce

On an idle, disposable Linux checkout with Python and Git run `bash tools/ci.sh`. Several negative tests intentionally print FAIL before the repair. The final shell exit status is authoritative. Source tests contain spoilers. The Linux script temporarily consumes CPU and can be sensitive to throttling.

For untested native integrations, check the dedicated Docker context, dependencies and free space first. Run setup, verify the baseline, inject, collect evidence and confirm verify fails for the intended reason. Follow the ticket-specific recovery and rerun verify before cleanup. A missing dependency, failed image pull during baseline setup, or unavailable cluster is not evidence of a successful incident injection.

Verifiers test specific outcomes. They do not assess every security condition or operational judgment. A user can defeat them by modifying tests. These are practice tools, not an adversarial grading system.

For a single CI/CD incident demonstration, tools/reproduce.py validates the incident number, runs a baseline, reproduces the expected failure twice and removes its own temporary fixture. Its exit status indicates reproducibility. Hosted Jenkins and GitHub Actions behavior is unverified. The manual demonstration and the regression suite have different purposes. See CICD.md.

## Supplementary incidents 131–150

Run `python3 tools/extra-test.py` for disposable baseline, fault, reset, repair and cleanup checks. This suite does not call AWS or grade narrative accuracy.
