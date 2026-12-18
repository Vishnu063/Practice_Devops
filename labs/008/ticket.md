# INC-008 · High load with idle CPU

The queue is backing up with 85 percent CPU idle. Drain the backlog within 60 seconds.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

The simulated I/O worker must complete at least 30 operations in a second. Latency is injected with sleep.

```bash
native/linux start 8
# Investigate and repair using FIELD.md
native/linux verify
native/linux cleanup
```
