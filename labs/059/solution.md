# Offline recovery example · 059

Run from repository root after gathering evidence.

```bash
./lab set delay=40
./lab inspect
./lab verify
```

Explain why this changes the observed last allowed check. Native tracks use their own commands and resources.

## Extended recovery

Set initialDelaySeconds to 25 or use a startup probe. The scaled warm-up is 15 seconds.

Check with `native/k8s verify`.
