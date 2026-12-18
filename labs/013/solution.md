# Offline recovery example · 013

Run from repository root after gathering evidence.

```bash
./lab set return_end=65535
./lab inspect
./lab verify
```

Explain why this changes the observed return port 48010 allowed. Native tracks use their own commands and resources.

## Extended recovery

See [the local resource example](cloud-solution.md). Compare trace.jsonl before and after the change.

Check with `native/cloud verify`.
