# INC-090 · Accidental deletion

Recover orders 2 and 3 from backup. Preserve newer order 4 and the revised value for order 1.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

SQLite uses scaled data. For 87 the unit is pages and the runway test performs 48 inserts.

```bash
native/sql start 90
# Investigate and repair using FIELD.md
native/sql verify
native/sql cleanup
```
