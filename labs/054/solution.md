# Offline recovery example · 054

Run from repository root after gathering evidence.

```bash
./lab set kubelet=running
./lab inspect
./lab verify
```

Explain why this changes the observed lease renewed. Native tracks use their own commands and resources.

## Extended recovery

Run docker start "$(cut -d " " -f1 .kind-lab/id)-worker" and wait for the node lease.

Check with `native/k8s verify`.
