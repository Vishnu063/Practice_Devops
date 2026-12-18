# INC-004 · Space missing after rotation

A deleted 60 MiB log has disappeared from the listing. New writes still fail.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

The lab log is 8 MiB. Preserve the existing writer and check its open descriptors.

```bash
native/linux start 4
# Investigate and repair using FIELD.md
native/linux verify
native/linux cleanup
```
