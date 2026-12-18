# Offline recovery example · 052

Run from repository root after gathering evidence.

```bash
./lab set unavailable=1
./lab inspect
./lab verify
```

Explain why this changes the observed first scheduling options. Native tracks use their own commands and resources.

## Extended recovery

Set maxUnavailable to 1 in the deployment strategy and reapply.

Check with `native/k8s verify`.
