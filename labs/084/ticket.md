# INC-084 · Connections exhausted

A scale-out breaks database logins. Reserve ten of 100 sessions for operators.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

SQLite uses scaled data. For 87 the unit is pages and the runway test performs 48 inserts.

```bash
native/sql start 84
# Investigate and repair using FIELD.md
native/sql verify
native/sql cleanup
```
