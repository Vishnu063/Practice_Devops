# INC-086 · Migration slowdown

A report slowed after a bulk load. The optimizer thinks only 20 rows exist. Preserve the new data.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

SQLite uses scaled data. For 87 the unit is pages and the runway test performs 48 inserts.

```bash
native/sql start 86
# Investigate and repair using FIELD.md
native/sql verify
native/sql cleanup
```
