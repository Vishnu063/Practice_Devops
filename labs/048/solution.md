# Offline recovery example · 048

Run from repository root after gathering evidence.

```bash
./lab set tag=v23
./lab inspect
./lab verify
```

Explain why this changes the observed registry response. Native tracks use their own commands and resources.

## Extended recovery

Use busybox:1.36.1. This fixture uses a missing Docker Hub tag instead of ECR.

Check with `native/k8s verify`.
