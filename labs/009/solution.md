# Offline recovery example · 009

Run from repository root after gathering evidence.

```bash
./lab set temp_files=3000
./lab inspect
./lab verify
```

Explain why this changes the observed available inodes. Native tracks use their own commands and resources.

## Extended recovery

```bash
find .linux/tmp -type f -delete
```

Check with `native/linux verify`.
