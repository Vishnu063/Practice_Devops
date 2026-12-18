# Offline recovery example · 053

Run from repository root after gathering evidence.

```bash
./lab set request=100
./lab inspect
./lab verify
```

Explain why this changes the observed utilization percent. Native tracks use their own commands and resources.

## Extended recovery

Restore a 10m CPU request. Verification checks HPA prerequisites only.

Check with `native/k8s verify`.
