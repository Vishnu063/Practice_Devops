# INC-009 · Writes fail with free bytes

A cache host reports 70 percent free disk but cannot create small files.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Reduce the fixture below 250 directory entries. No host filesystem is filled.

```bash
native/linux start 9
# Investigate and repair using FIELD.md
native/linux verify
native/linux cleanup
```
