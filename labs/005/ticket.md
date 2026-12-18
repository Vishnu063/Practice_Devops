# INC-005 · Orders socket timeout

Loopback requests succeed. Other hosts in the service subnet time out.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

The approved client connects to 127.0.0.2 and the port in .linux/port. Use only loopback addresses.

```bash
native/linux start 5
# Investigate and repair using FIELD.md
native/linux verify
native/linux cleanup
```
