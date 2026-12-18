# Offline recovery example · 057

Run from repository root after gathering evidence.

```bash
./lab set loaded=8
./lab inspect
./lab verify
```

Explain why this changes the observed worker value. Native tracks use their own commands and resources.

## Extended recovery

Run native/k8s kubectl rollout restart deploy/catalog. Wait for completion.

Check with `native/k8s verify`.
