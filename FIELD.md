# Operator field guide · 001–100

For 101–130 see [the CI/CD shift guide](CICD.md).

Work from the repository root as a regular user. For a separate setup and injection use, for example, `native/cloud setup 12`, `native/cloud verify`, then `native/cloud inject`. After editing, verify again. Use the same driver for reset and cleanup. A start action includes setup and inject. If a baseline fails, resolve that dependency before treating it as an incident. The offline console remains available independently.

## Linux

Use `native/linux start 1` through `native/linux start 10`. Investigate .linux with ps, top, du, stat, find, cat, /proc/PID/fd and the local journal where present. Never target unrelated processes. Workers for 1, 4, 5 and 8 expire after five minutes. Reset to reprovision them. A restart action is available for 1, 5 and 8. Use only the supplied loopback addresses for 5. For 2 and 10 the verify action launches a short-lived child and writes its errors to .linux/journal.

Incidents 3 and 9 enforce small local file budgets. They do not fill a disk. Incident 4 uses a real unlinked file. Incident 6 checks filesystem modes without sshd, 7 models service working directory, and 8 simulates I/O delay. Numbers, resource sizes and timing can differ from the production ticket. The extended instructions in the ticket give the exercise targets.

## AWS-style requests

```bash
native/cloud start 12
ls -la .cloud-lab
tail .cloud-lab/trace.jsonl
native/cloud verify
```

Each run sends HTTP requests to an ephemeral loopback port. Inspect JSON resource files in .cloud-lab, edit the resource with your editor and retry. Keep service and INC unchanged. HTTP statuses reflect simulated decisions. There is no AWS CLI endpoint, actual VPC, billed ALB, live IAM evaluation or real Route 53 propagation. The trace is simplified. Use the incident to explain which live evidence would confirm the cause. For 19 check twenty spokes, for 20 the illustrative charge is $0.05 per GiB, for 23 each slot handles one request per second, for 24 startup takes 120 seconds. For 31 keep version 8 revoked. For 36 review cloudtrail.jsonl.

## Docker, Prometheus and Grafana

Requires Docker Engine with Compose v2 and registry access. Use a dedicated local Docker context. Example commands follow.

```bash
native/compose start 38
native/compose dc ps -a
native/compose dc logs --tail 50
native/compose dc config
native/compose apply
native/compose verify
native/compose cleanup
```

Edit .compose-lab/stack.json or the mounted files before apply. The lab publishes only ephemeral loopback ports. Use `native/compose dc port web 8080` for the healthy mapping. For 76 and 77 use `native/compose dc port prom 9090`. For 77 use `native/compose dc port grafana 3000` and open /d/shop/orders through an SSH local tunnel. Anonymous dashboard viewing is enabled inside this disposable setup. Do not publish it. Allow time for the first scrape or dashboard load. The Grafana verifier reads the panel query and executes it against Prometheus. It does not check browser rendering.

40 and 44 use small image and cache budgets. 41 needs cgroup memory control. 43 verifies persistence by recreating the lab service. No global prune operations are used.

## Kubernetes

Requires a local Docker daemon, kind, kubectl and Helm for 63. Use a machine with enough RAM and disk for kind. Budget at least 4 GiB for a single-node lab and substantially more for 54 and 60, which create three and four nodes respectively. Avoid small burstable machines for these. Check Docker context and available disk before starting. Downloads need registry access. Cleanup removes the disposable cluster and its volumes.

```bash
native/k8s start 49
native/k8s kubectl get pods,deploy,svc,endpointslices -o wide
native/k8s kubectl get events --sort-by=.metadata.creationTimestamp
native/k8s kubectl describe deployment catalog
native/k8s verify
native/k8s cleanup
```

Use the wrapper so commands target the generated cluster and drill namespace. Do not use an unrelated default context. Edit .kind-lab/objects.json then run `native/k8s apply`, or use the wrapper to repair the live objects. 63 uses .kind-lab/values.yaml. Wait for convergence before verifying. Rendered state is authoritative for 64. For 54 inspect .kind-lab/id and the matching local Docker worker. A stopped worker takes time to become NotReady. If cluster creation fails, keep .kind-lab/id and use cleanup before retrying.

Scope limits include a local registry tag error in 48, backend wiring without a controller in 50, CPU request validation without metrics-server in 53, a disposable worker stop in 54, a surrogate ConfigMap finalizer in 58, a missing Secret reference in 61, policy selection without a policy-enforcing CNI in 62, a Helm build marker in 63 and server rejection of a removed API in 64. No cluster upgrade is performed. The Service probe uses in-cluster wget. Kind networking and image availability can affect results.

## Terraform

Use Terraform CLI >= 1.5 with a clean local environment. The built-in terraform_data resource needs no provider download. All objects and bindings are disposable. No AWS API is used.

```bash
native/terraform-lab start 68
terraform -chdir=.tf-lab state list
terraform -chdir=.tf-lab plan
native/terraform-lab verify
native/terraform-lab cleanup
```

Inspect .tf-lab/main.tf and runner files. Check the plan before any apply. Use only this disposable folder. Verification requires a clean plan and preserved fixture IDs. 65 and 66 check a local runner policy and lock marker. 67 mutates a local state fixture. 69 and 71 simulate missing state bindings and use snapshots. They do not run a real partial cloud apply or provider import. 72 changes the required version and 74 checks a local precondition. Never copy or edit production state based on the fixture instructions.

## SQLite

```bash
native/sql start 85
native/sql query "SELECT name,sql FROM sqlite_master"
native/sql verify
native/sql cleanup
```

The working database is .sql-lab/app.db. The query command executes one statement and prints up to 20 rows. You may use Python sqlite3 for multi-statement transactions. The dataset has 100,000 orders in 85–86. For 84 the pool budget is simulated using real local connections. Incident 87 operates on database page limits. For 90 keep the original backup intact and preserve newer writes.

## SRE replay

```bash
native/replay start 80
ls -la .replay
cat .replay/trace.jsonl
cat .replay/pager.jsonl
native/replay verify
native/replay cleanup
```

Edit .replay/runbook.json and rerun the replay with verify. Save relevant evidence before rerunning because logs are replaced. For incidents 91 and 100 write your own report in .replay/report.md. Automated checks assess structure only. The replay uses compressed time, synthetic traffic, traces and dependency statuses. Incident 98 copies real local rows but computes RTO from configured durations. Incident 99 replays duplicate events.

## Git, delivery and DevSecOps

```bash
native/delivery start
git -C .delivery log --oneline
native/delivery verify
native/delivery cleanup
```

The bonus fixture has a local repository with two changes and a release gate. Preserve the later change and a clean committed worktree. All credentials are dummy markers. This policy check is intentionally small and does not replace a vulnerability scanner. See [the separate recovery notes](DELIVERY-SOLUTION.md) after attempting it. Jenkinsfile and .github/workflows/drills.yml run the same suite as `bash tools/ci.sh` on a clean Linux checkout. Set the Jenkins agent label to match a disposable Linux agent. Do not run CI in an active practice directory.
