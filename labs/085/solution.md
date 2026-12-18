# Offline recovery example · 085

Run from repository root after gathering evidence.

```bash
./lab set index_col=customer_id
./lab inspect
./lab verify
```

Explain why this changes the observed estimated rows examined. Native tracks use their own commands and resources.

## Extended recovery

```bash
native/sql query 'CREATE INDEX customer ON orders(customer_id)'
```

Check with `native/sql verify`.
