# Offline recovery example · 043

Run from repository root after gathering evidence.

```bash
./lab set type=volume
./lab inspect
./lab verify
```

Explain why this changes the observed read after recreation. Native tracks use their own commands and resources.

## Extended recovery

Mount orders at /data. Verification writes order 42 and recreates web. Run `native/compose apply` after editing.

Check with `native/compose verify`.
