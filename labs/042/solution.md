# Offline recovery example · 042

Run from repository root after gathering evidence.

```bash
./lab set backend=shop
./lab inspect
./lab verify
```

Explain why this changes the observed embedded dns lookup. Native tracks use their own commands and resources.

## Extended recovery

Attach client to the shop network used by web. Run `native/compose apply` after editing.

Check with `native/compose verify`.
