# INC-010 · Intermittent accept failures

The API rejects new sockets after traffic ramps up. Support 200 clients.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Serve 200 clients plus 32 internal descriptors. Check the journal after verification.

```bash
native/linux start 10
# Investigate and repair using FIELD.md
native/linux verify
native/linux cleanup
```
