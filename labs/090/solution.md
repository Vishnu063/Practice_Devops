# Offline recovery example · 090

Run from repository root after gathering evidence.

```bash
./lab set live=1z,2b,3c,4d
./lab inspect
./lab verify
```

Explain why this changes the observed current row count. Native tracks use their own commands and resources.

## Extended recovery

```bash
python3 - <<'END'
import sqlite3
with sqlite3.connect('.sql-lab/app.db') as db:
    db.execute("ATTACH DATABASE '.sql-lab/backup.db' AS old")
    db.execute("INSERT OR IGNORE INTO main.orders SELECT * FROM old.orders")
END
```

Check with `native/sql verify`.
