# Offline recovery example · 008

Run from repository root after gathering evidence.

```bash
./lab set iops=100
./lab inspect
./lab verify
```

Explain why this changes the observed drain time seconds. Native tracks use their own commands and resources.

## Extended recovery

```bash
echo 0.01 > .linux/delay
```

Check with `native/linux verify`.
