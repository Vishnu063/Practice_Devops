# Offline recovery example · 005

Run from repository root after gathering evidence.

```bash
./lab set listen=0.0.0.0
./lab inspect
./lab verify
```

Explain why this changes the observed remote tcp destination. Native tracks use their own commands and resources.

## Extended recovery

```bash
echo 127.0.0.2 > .linux/bind
native/linux restart
```

Check with `native/linux verify`.
