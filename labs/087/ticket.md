# INC-087 · Storage warning

Database free space will run out soon. Retain 80 GiB of data and provide 48 hours of runway under a 150 GiB cap.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

SQLite uses scaled data. For 87 the unit is pages and the runway test performs 48 inserts.

```bash
native/sql start 87
# Investigate and repair using FIELD.md
native/sql verify
native/sql cleanup
```
