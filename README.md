# Practice DevOps · 150 incident drills

Practise one incident at a time on a disposable Linux host. The [catalog](CATALOG.md) follows the original 100 interview scenarios. A separate Git, CI and DevSecOps exercise is included. The original 30 CI/CD questions are now incidents 101–130, in the same order.

## Installation and prerequisites

Follow [INSTALL.md](INSTALL.md) for Ubuntu EC2 setup, installation commands, version checks and optional tools. Install only the tools needed for your selected track.

## Supplementary interview practice · 131–150

Keep 001–130 as the original seven-day track. Use these 20 drills for focused retests. Work in a disposable Linux checkout as a regular user with Bash, Git and Python 3.10+. Save your evidence outside .practice before reset or cleanup.

```bash
./lab start 131
./lab inspect
./lab verify
```

The initial verification should fail. Edit the indicated file in .practice, then repeat `./lab verify`. Use `./lab reset` to repeat the same failure or `./lab cleanup` to discard the workspace before the next ticket. See [all tickets](CATALOG.md) and use hint.md only after your first attempt.

| IDs | What you practise |
|---|---|
| 131–134 | Execute Bash jobs under cron-like conditions without modifying system crontabs |
| 135–137 | Interpret real loopback TCP probes with modeled port and address configuration |
| 138–140 | Resolve a Git conflict, revert a bad commit and recover a lost fix |
| 141–142 | Investigate S3 and KMS using supplied evidence |
| 143–145 | Calculate an SLI, remaining error budget and SLA versus SLO outcomes |
| 146–148 | Compare sample evidence with read-only AWS CLI queries in an authorized sandbox |
| 149–150 | Write an incident update and blameless RCA |

For 141–148 the checker grades the sample answer only. Track live AWS CLI completion separately. For 149–150 it checks structure only. Review claims, timing and ownership manually. Use dummy evidence and keep credentials out of reports.

Before each command, predict the result. Afterward explain what it rules out and choose the next test. Record whether you used hints. Give a 60–90 second explanation of impact, proof, repair and prevention. Then try a second failure without hints, pairing 131 with 132, 135 with 136, or 138 with 140.

## Start the CI/CD track

From this directory on a disposable Ubuntu machine with Python 3.10+, Git 2.28+ and Bash, run the following.

```bash
./lab start 101
./lab inspect
git -C .practice/repo log --oneline -5
```

See [CICD.md](CICD.md) for the 30 incident interfaces and simulation limits. Investigate inside .practice, then use `./lab verify`. After saving your evidence run `./lab cleanup`. For a fresh attempt use `./lab reset`. The CI/CD track uses the same command for all 30 incidents. The exercise does not need Docker, AWS access, Jenkins credentials or GitHub tokens.

## First Linux shift

Use Ubuntu 22.04 or 24.04 with Python 3.10+, Git, Bash and procps. Install only missing packages. No AWS credentials, open inbound ports or root execution are required for the Linux exercise.

```bash
sudo apt-get update
sudo apt-get install -y python3 git procps unzip
git clone https://github.com/Vishnu063/Practice_Devops.git
cd Practice_Devops
native/linux start 1
```

Start on an **idle practice machine**. Incident 001 intentionally burns a fraction of one CPU core for up to five minutes. Do not run on a production host, a shared build agent, or a machine with critical workloads. A burstable EC2 instance can spend CPU credits. Existing EC2, disk, download and data charges may apply.

Read the ticket, inspect the worker under .linux and capture your evidence. The program prints the healthy baseline before injecting the incident. Check progress with these commands.

```bash
ps -p "$(cat .linux/pid)" -o pid,etime,pcpu,rss,args
ls -la .linux
native/linux verify
```

If the worker expires or you want another attempt, use `native/linux reset`. After recording your findings, use `native/linux cleanup`. Reset discards your edits. Keep notes outside the exercise directory. For 001 the worker rereads its runtime settings. Do not kill the worker to reduce CPU.

## Choose a track

Numbers 001–100 each have a small offline console drill and a separate extended exercise. Numbers 101–130 use the local pipeline runner directly. The states are independent. Use one at a time. See [FIELD.md](FIELD.md) for actual paths, assumptions, and tools. Check [TESTING.md](TESTING.md) before running native integrations.

| IDs | Extended command | Exercise |
|---|---|---|
| 001–010 | native/linux | Local processes, filesystem fixtures, sockets and resource limits |
| 011–036, 083, 088 | native/cloud | HTTP replay of AWS-shaped routing, identity and recovery decisions |
| 037–044, 076–077 | native/compose | Docker workloads, Prometheus, Grafana |
| 045–064 | native/k8s | Isolated kind cluster, Kubernetes and Helm |
| 065–074 | native/terraform-lab | Local Terraform state, lifecycle and runner controls |
| 075, 078–082, 089, 091–100 | native/replay | Event replays, checks, runbooks and incident reports |
| 084–087, 090 | native/sql | SQLite query plans, limits, backup and recovery |
| 101–130 | ./lab | Local CI/CD incidents, Git, HTTP, SQLite and modeled tool behavior |
| Bonus | native/delivery | Git recovery and a local release policy check |

For any numbered extended track from 001 to 100 replace DRIVER with the command from the table and N with a number. The start action provisions a healthy environment and injects the fault. Setup and inject are also separate actions.

```text
DRIVER start N
DRIVER verify
DRIVER reset
DRIVER cleanup
```

**Offline console for 001–100** runs without Docker. It is a simplified configuration and budget simulator using real Git history. It cannot establish readiness for live cloud operations by itself.

```bash
./lab list
./lab start 49
./lab ticket
./lab inspect
./lab history
git -C .practice log --oneline
# Edit the JSON in .practice or use ./lab set property=value
./lab verify
./lab cleanup
```

The console supports `./lab reset`. Each labs/NNN folder also has executable setup.sh, inject.sh, verify.sh, reset.sh and cleanup.sh wrappers for the console. Run setup before inject. A failed verification exits nonzero. The ticket is safe to read. Open hint.md only after trying, solution.md after documenting your reasoning, and rca.md for review. Exercise code, Git diffs and tests may reveal the fix.

## Team lead review

Submit one [incident report](REPORT.md) at a time in chat. Remove secrets, tokens, account IDs and private addresses. I can evaluate the evidence you share. The repository does not send anything to an evaluator and cannot monitor your EC2 terminal. A passing verifier alone proves only the tested condition.

## Safety and cost

- Use a fresh standalone extraction. No installer touches IAM, cloud networking, AWS services, host firewalls, SSH settings or systemd. No AWS SDK or cloud backend is required.
- All practice data is disposable. Never put valuable files inside one of the hidden training folders. Use the corresponding cleanup command before moving or deleting the checkout. Do not edit identity markers, kubeconfig paths or project names.
- Docker access is powerful. Use a local disposable Docker host with no unrelated workloads. Image downloads, persistent cache and a stopped EC2 instance's attached storage may still cost money. Native cleanup removes the exercise resources. It leaves shared Docker images and cache alone.
- Hooks for GitHub Actions and Jenkins are included. Review the workflow before pushing. It runs on push and pull requests and may consume hosted runner minutes. The CI suite intentionally exercises a bounded CPU incident on a test agent.

## Publish your own copy

[coverage.csv](coverage.csv) lists each scenario and test level. The ZIP is a source tree without Git history. To publish, choose an empty repository you control, inspect the staged files, and check your authenticated Git identity before pushing. Ignore all transient lab data. Never add AWS credentials or a kubeconfig.

```bash
git init -b main
git add .
git status --short
git commit -m "Add 150 incident drills and local regression suite"
git remote add origin https://github.com/YOUR-ACCOUNT/Practice_Devops.git
git push -u origin main
```

Replace YOUR-ACCOUNT with the repository owner. If the remote already has commits, reconcile them normally without force-pushing.
