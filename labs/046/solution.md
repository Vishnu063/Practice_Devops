# Offline recovery example · 046

Run from repository root after gathering evidence.

```bash
./lab set limit=192
./lab inspect
./lab verify
```

Explain why this changes the observed last termination. Native tracks use their own commands and resources.

## Extended recovery

Set the memory limit to 128Mi. The workload allocates 35 MiB to tmpfs.

Check with `native/k8s verify`.
