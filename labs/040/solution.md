# Offline recovery example · 040

Run from repository root after gathering evidence.

```bash
./lab set build_tools=0
./lab inspect
./lab verify
```

Explain why this changes the observed compressed model mib. Native tracks use their own commands and resources.

## Extended recovery

Remove the COPY of /tools in Dockerfile. This scaled fixture uses a 16 MB image budget. Run `native/compose apply` after editing.

Check with `native/compose verify`.
