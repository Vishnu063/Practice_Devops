# INC-031 · Rotation outage

The inventory worker fails authentication after a scheduled credential rotation. Keep the old version disabled.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise



```bash
native/cloud start 31
# Investigate and repair using FIELD.md
native/cloud verify
native/cloud cleanup
```
