# CI/CD shift guide · 101–130

The 30 original questions are numbered in order, starting with Jenkins job failure at 101. Pick **one**. No live AWS, GitHub or Jenkins account is needed. Work on a disposable Linux checkout as a normal user with Python 3.10+, Git 2.28+, Bash, sed and standard Linux utilities. Use the repository root for all commands below.

## First shift

```bash
./lab start 101
./lab inspect
cat .practice/console.log
git -C .practice/repo log --oneline -5
```

A successful start means the baseline passed and the incident was reproduced. A FAIL in the build log is expected. Inspect the ticket with `./lab ticket`. Repair the fixture in .practice. Do not edit the lab runner or tests to turn a check green. In Git incidents, work in `.practice/repo`, which is an independent local repository without a remote. Keep local history intact. Use the editor of your choice. The older console's set command only applies to incidents 001–100.

```bash
./lab verify
./lab history
```

Save your report and any evidence **outside** .practice. Verification appends results and may refresh generated artifacts. Reset discards your attempt and starts the same broken case again. Cleanup removes the active fixture including its nested Git history.

```bash
./lab reset
./lab cleanup
```

For a separate baseline run, use `labs/101/setup.sh`, then `labs/101/verify.sh`, then `labs/101/inject.sh`. The per-incident verify, reset and cleanup scripts call the same driver. Do not start an incident twice. Only use the supplied fixture files and dummy identities. Jobs execute local Python from the practice repository, so keep untrusted code out of it.

## Evidence and input formats

This table describes the local interfaces. It does not require you to use the reference repair. All paths below are under .practice. Compare both successful and failed stages in console.log.

| ID | Evidence or controls |
|---|---|
| 101 | Run Python unit tests inside repo. Compare working files, commits and the last green run. A repair must be committed. |
| 102 | cache.key supports {digest} for the dependency lock digest and {run} for the build ID. The cold and warm run durations are modeled. |
| 103 | Inspect agents and journal. The resume file accepts an agent and a stage, either migrate or promote. Check replayed.log for duplicate side effects. |
| 104 | labels is a space-separated conjunction. Inspect workers.json. Signing requires Linux and a trusted signing worker. |
| 105 | Inspect credential-id and grants.json. A local grant check precedes a real clone. No private GitHub API is contacted. |
| 106 | Compare artifact-name with dist, manifest.sha256 and tar contents. |
| 107 | Inspect workspace file sizes including retained data. Only remove disposable lab files. The runner enforces a quota without filling the host disk. |
| 108 | Repository and action grants are local text files. One action per line. Watch the upload sequence in console.log. |
| 109 | The live pointer accepts an immutable release number. Compare releases.json and checkout results. |
| 110 | Each space-separated operation in steps runs once. Inspect customer status after each action, including the cutover. |
| 111 | lock.key supports {environment} and {run}. Two concurrent workers contend for real Linux file locks. The log records their write order. |
| 112 | Compare dev.endpoint and prod.endpoint to inventory. Leave build outputs alone. |
| 113 | Check readiness against the HTTP route table. A simple controller model probes a local server and counts ready replicas. |
| 114 | Inspect revisions and ledger. helm.request accepts continue or rollback followed by a revision. Inspect reconciled after recovery. |
| 115 | The gate file specifies a path followed by warn or rollback. Healthy and broken candidate checks run on loopback. |
| 116 | Compare event.json and workflow.json. This runner implements only push branch filters and simple path globs, not the entire Actions expression language. |
| 117 | Inspect repo history and current files. The original shared commit must remain an ancestor of your new HEAD. |
| 118 | Inspect registry, revision and the approved commit. Artifact names are full Git commit IDs. Compare contents with the source at HEAD. |
| 119 | Inspect Git status, the index and both parents. Resolve the conflict inside repo and complete the merge. |
| 120 | policy is a space-separated list of controls. The log labels the missing condition for each test event. Rerun after adding a control. |
| 121 | Compare base-image, inventory.json and advisory.json. Only synthetic package metadata is used. |
| 122 | Inspect build.log, trail and restricted evidence. Use one response action per line. Supported operations include review trail, rotate new, mask, restrict-log, revoke old and ignore. The old evidence stays private. No real key is used. |
| 123 | Inspect repo/parse.py and repo/test_parse.py. Coverage is measured over the function and return lines using Python tracing. This is a teaching metric. |
| 124 | The immutable test clock is 1000. Issuer rows contain subject, audience, issue time and expiry. Select a lease ID in lease. |
| 125 | bindings contains one environment and role per line. The local convention is ENV-reader for a scoped account or shared for broad access. Inspect all nine access decisions. |
| 126 | Compare upstream and the direct service paths. Local HTTP requests represent front-door and direct probes. |
| 127 | query-mode accepts per-item or batch. Real SQLite query counts drive the modeled dependency timings. |
| 128 | Inspect orders.db with Python sqlite3. Edit migration.sql. A candidate is run twice on a temporary database before the verified copy replaces the fixture. recovery holds a reference patch. Never apply this to a real database. |
| 129 | replay-target takes production or snapshot followed by a build number. The runner blocks live writes and validates the source checksum. |
| 130 | alert contains the consecutive failure count and destination (dev or oncall). series has one sample per minute. Compare outbox against the incident timeline. |

## Training and integration boundaries

The Git operations, file checks, Python tests, locks, loopback HTTP and SQLite actions run locally. Jenkins queue and runner state, registry actions, managed cloud permissions, Helm and Kubernetes lifecycle, Actions event filters, Trivy-style advisories, SonarQube-style checks and notification delivery are teaching models. The labs do not run a real Jenkins controller or invoke those hosted APIs. A pass demonstrates the fixture contract only.

The Jenkinsfile and GitHub Actions workflow run regression checks on a clean checkout. They have not been executed on hosted agents. Run `python3 tools/pipeline-test.py` for the 30 new cases alone. The regression script reads the solution files. Avoid reading it before attempting a lab. For the earlier Docker, Kubernetes and Terraform exercises see [FIELD.md](FIELD.md).

## Optional CI demonstration

Use `python3 tools/reproduce.py 101` to reproduce a single failure in a temporary directory. The script first checks the baseline and then checks that the injected incident fails. It prints build evidence and discards the temporary files. A green demonstration job means **the failure was reproduced**. It does not mark the incident solved.

To run the same demonstration on a configured Jenkins Linux agent, use the DRILL parameter. For GitHub Actions use the manual Incident regression workflow and set drill. Use a number from 101 to 130. The default all runs the regression suite. The hosted configurations are included for optional use and were not run on those services. For an interactive attempt, use `./lab start 101` instead.
