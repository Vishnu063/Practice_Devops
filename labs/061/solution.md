# Offline recovery example · 061

Run from repository root after gathering evidence.

```bash
./lab set secret=prod
./lab inspect
./lab verify
```

Explain why this changes the observed secret available locally. Native tracks use their own commands and resources.

## Extended recovery

Change secretKeyRef.name to runtime.

Check with `native/k8s verify`.
