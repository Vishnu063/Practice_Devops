# INC-042 · Backend unreachable

The frontend fails to resolve its backend by service name. Both containers are healthy.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Use dynamic loopback ports from the Compose inventory. The fixture uses scaled resources and local containers.

```bash
native/compose start 42
# Investigate and repair using FIELD.md
native/compose verify
native/compose cleanup
```
