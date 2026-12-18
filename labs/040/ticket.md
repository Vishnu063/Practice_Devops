# INC-040 · Bloated image

The release image grew dramatically. Keep the runtime under 150 MiB with its required binary.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Use dynamic loopback ports from the Compose inventory. The fixture uses scaled resources and local containers.

```bash
native/compose start 40
# Investigate and repair using FIELD.md
native/compose verify
native/compose cleanup
```
