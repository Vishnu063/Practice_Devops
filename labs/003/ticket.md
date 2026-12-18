# INC-003 · Root volume full

Uploads fail although the biggest visible file is only 30 MiB. Keep the audit files.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Reduce workspace file bytes below 4 MiB while retaining the 1 MiB audit file. This uses a fixture quota.

```bash
native/linux start 3
# Investigate and repair using FIELD.md
native/linux verify
native/linux cleanup
```
