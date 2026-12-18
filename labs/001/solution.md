# Offline recovery example · 001

Run from repository root after gathering evidence.

```bash
./lab set poll_ms=100
./lab inspect
./lab verify
```

Explain why this changes the observed poll calls per second. Native tracks use their own commands and resources.

## Extended recovery

```bash
echo 0.2 > .linux/poll
```

Check with `native/linux verify`.
