# INC-002 · Export jobs disappearing

Large exports vanish before completion. Preserve at least two concurrent jobs.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Run a batch of at least 10 items inside a 96 MiB address-space limit. Check .linux/journal.

```bash
native/linux start 2
# Investigate and repair using FIELD.md
native/linux verify
native/linux cleanup
```
