# Offline recovery example · 044

Run from repository root after gathering evidence.

```bash
./lab set cache=5
./lab inspect
./lab verify
```

Explain why this changes the observed free gib. Native tracks use their own commands and resources.

## Extended recovery

Remove .compose-lab/cache/build only. The local cap is 1 MiB. Run `native/compose apply` after editing.

Check with `native/compose verify`.
