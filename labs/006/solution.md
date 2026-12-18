# Offline recovery example · 006

Run from repository root after gathering evidence.

```bash
./lab set key_mode=600
./lab inspect
./lab verify
```

Explain why this changes the observed strictmodes rejection. Native tracks use their own commands and resources.

## Extended recovery

```bash
chmod 600 .linux/authorized_keys
```

Check with `native/linux verify`.
