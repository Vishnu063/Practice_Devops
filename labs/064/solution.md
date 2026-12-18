# Offline recovery example · 064

Run from repository root after gathering evidence.

```bash
./lab set api=apps/v1
./lab inspect
./lab verify
```

Explain why this changes the observed discovery match. Native tracks use their own commands and resources.

## Extended recovery

Change Deployment apiVersion to apps/v1 and apply. This tests API removal against the current cluster version.

Check with `native/k8s verify`.
