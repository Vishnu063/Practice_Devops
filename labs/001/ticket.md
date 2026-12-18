# INC-001 · Checkout CPU alarm

Checkout is using a full core during quiet hours. Keep the worker serving orders.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Reduce idle CPU below 25% of one core while maintaining a heartbeat at least twice per second. CPU load ends within five minutes.

```bash
native/linux start 1
# Investigate and repair using FIELD.md
native/linux verify
native/linux cleanup
```
