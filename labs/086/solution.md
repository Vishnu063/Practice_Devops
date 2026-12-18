# Offline recovery example · 086

Run from repository root after gathering evidence.

```bash
./lab set estimate=500000
./lab inspect
./lab verify
```

Explain why this changes the observed estimate ratio. Native tracks use their own commands and resources.

## Extended recovery

```bash
native/sql query 'ANALYZE'
```

Check with `native/sql verify`.
