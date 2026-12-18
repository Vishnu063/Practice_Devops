# INC-041 · Exit code 137

A report container exits during large exports. Keep total memory under 512 MiB.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Use dynamic loopback ports from the Compose inventory. The fixture uses scaled resources and local containers.

```bash
native/compose start 41
# Investigate and repair using FIELD.md
native/compose verify
native/compose cleanup
```
