# INC-037 · Worker exits on startup

The container exits before opening its HTTP port. Restore the worker without changing the image.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Use dynamic loopback ports from the Compose inventory. The fixture uses scaled resources and local containers.

```bash
native/compose start 37
# Investigate and repair using FIELD.md
native/compose verify
native/compose cleanup
```
