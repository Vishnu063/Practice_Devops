# Offline recovery example · 010

Run from repository root after gathering evidence.

```bash
./lab set nofile=512
./lab inspect
./lab verify
```

Explain why this changes the observed descriptor headroom. Native tracks use their own commands and resources.

## Extended recovery

```bash
echo 300 > .linux/soft
```

Check with `native/linux verify`.
