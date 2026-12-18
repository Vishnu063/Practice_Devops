# INC-006 · SSH access lost

Approved operations user can no longer log in. Preserve key-only authentication.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Only a dummy key and permission check are used. Host SSH stays untouched.

```bash
native/linux start 6
# Investigate and repair using FIELD.md
native/linux verify
native/linux cleanup
```
