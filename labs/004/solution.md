# Offline recovery example · 004

Run from repository root after gathering evidence.

```bash
./lab set open_unlinked=0
./lab inspect
./lab verify
```

Explain why this changes the observed df minus du mib. Native tracks use their own commands and resources.

## Extended recovery

```bash
kill -HUP "$(cat .linux/pid)"
sleep 1
```

Check with `native/linux verify`.
