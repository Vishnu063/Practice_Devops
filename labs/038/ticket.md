# INC-038 · Published port refuses traffic

The web process responds inside its container. Host port 18080 refuses connections.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Use dynamic loopback ports from the Compose inventory. The fixture uses scaled resources and local containers.

```bash
native/compose start 38
# Investigate and repair using FIELD.md
native/compose verify
native/compose cleanup
```
