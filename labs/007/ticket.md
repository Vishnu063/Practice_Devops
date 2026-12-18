# INC-007 · Manual start only

An invoice worker runs from a shell but fails under its unit account.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Reproduce the service working directory issue locally. The fixture uses a subprocess instead of systemd.

```bash
native/linux start 7
# Investigate and repair using FIELD.md
native/linux verify
native/linux cleanup
```
