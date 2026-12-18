# Offline recovery example · 056

Run from repository root after gathering evidence.

```bash
./lab set policy=ClusterFirst
./lab inspect
./lab verify
```

Explain why this changes the observed resolver used. Native tracks use their own commands and resources.

## Extended recovery

Remove dnsConfig and use ClusterFirst DNS policy.

Check with `native/k8s verify`.
