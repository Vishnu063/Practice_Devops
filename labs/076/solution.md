# Offline recovery example · 076

Run from repository root after gathering evidence.

```bash
./lab set target=9091
./lab inspect
./lab verify
```

Explain why this changes the observed scrape up. Native tracks use their own commands and resources.

## Extended recovery

Set the target in prometheus.yml to localhost:9090 and recreate the services. Run `native/compose apply` after editing.

Check with `native/compose verify`.
