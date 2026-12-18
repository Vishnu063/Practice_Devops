# Offline recovery example · 025

Run from repository root after gathering evidence.

```bash
./lab set max_size=5
./lab inspect
./lab verify
```

Explain why this changes the observed permitted scale out. Native tracks use their own commands and resources.

## Extended recovery

See [the local resource example](cloud-solution.md). Compare trace.jsonl before and after the change.

Check with `native/cloud verify`.
