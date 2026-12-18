# INC-043 · Orders disappear

Order data disappears after the application container is replaced. Preserve the record across two replacements.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Use dynamic loopback ports from the Compose inventory. The fixture uses scaled resources and local containers.

```bash
native/compose start 43
# Investigate and repair using FIELD.md
native/compose verify
native/compose cleanup
```
