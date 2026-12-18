# Offline recovery example · 077

Run from repository root after gathering evidence.

```bash
./lab set filter_job=orders
./lab inspect
./lab verify
```

Explain why this changes the observed matching series. Native tracks use their own commands and resources.

## Extended recovery

Change the series filter in orders.json to orders. Recreate the services to reload provisioning. Run `native/compose apply` after editing.

Check with `native/compose verify`.
