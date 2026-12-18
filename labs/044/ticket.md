# INC-044 · Builder volume full

Docker storage is saturated. Recover 30 GiB without deleting active images or persistent data.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Use dynamic loopback ports from the Compose inventory. The fixture uses scaled resources and local containers.

```bash
native/compose start 44
# Investigate and repair using FIELD.md
native/compose verify
native/compose cleanup
```
