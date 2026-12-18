# Offline recovery example · 007

Run from repository root after gathering evidence.

```bash
./lab set cwd=/srv/bill
./lab inspect
./lab verify
```

Explain why this changes the observed resolved configuration. Native tracks use their own commands and resources.

## Extended recovery

```bash
echo bill > .linux/WorkingDirectory
```

Check with `native/linux verify`.
