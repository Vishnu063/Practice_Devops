# Offline recovery example · 003

Run from repository root after gathering evidence.

```bash
./lab set hidden_cache=10
./lab inspect
./lab verify
```

Explain why this changes the observed allocated mib. Native tracks use their own commands and resources.

## Extended recovery

```bash
rm .linux/.cache/objects
```

Check with `native/linux verify`.
