# Offline recovery example · 087

Run from repository root after gathering evidence.

```bash
./lab set capacity=140
./lab inspect
./lab verify
```

Explain why this changes the observed hours remaining. Native tracks use their own commands and resources.

## Extended recovery

```bash
echo $(( $(cat .sql-lab/max_pages) + 50 )) > .sql-lab/max_pages
```

Check with `native/sql verify`.
