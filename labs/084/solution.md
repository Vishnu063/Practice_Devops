# Offline recovery example · 084

Run from repository root after gathering evidence.

```bash
./lab set per_instance=12
./lab inspect
./lab verify
```

Explain why this changes the observed remaining sessions. Native tracks use their own commands and resources.

## Extended recovery

```bash
echo 12 > .sql-lab/pool
```

Check with `native/sql verify`.
