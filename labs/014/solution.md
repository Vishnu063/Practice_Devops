# Offline recovery example · 014

Run from repository root after gathering evidence.

```bash
./lab set interface=dhcp
./lab inspect
./lab verify
```

Explain why this changes the observed system and guest status. Native tracks use their own commands and resources.

## Extended recovery

See [the local resource example](cloud-solution.md). Compare trace.jsonl before and after the change.

Check with `native/cloud verify`.
