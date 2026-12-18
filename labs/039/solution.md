# Offline recovery example · 039

Run from repository root after gathering evidence.

```bash
./lab set destination=/app/config
./lab inspect
./lab verify
```

Explain why this changes the observed mounted path. Native tracks use their own commands and resources.

## Extended recovery

Bind ./site to /www read only. Run `native/compose apply` after editing.

Check with `native/compose verify`.
