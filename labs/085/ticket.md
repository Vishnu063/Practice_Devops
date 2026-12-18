# INC-085 · Database CPU spike

Order lookup scans a million rows per request. Keep the existing query and reduce rows examined below 100.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

SQLite uses scaled data. For 87 the unit is pages and the runway test performs 48 inserts.

```bash
native/sql start 85
# Investigate and repair using FIELD.md
native/sql verify
native/sql cleanup
```
