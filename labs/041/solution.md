# Offline recovery example · 041

Run from repository root after gathering evidence.

```bash
./lab set heap=256
./lab inspect
./lab verify
```

Explain why this changes the observed oom flag. Native tracks use their own commands and resources.

## Extended recovery

Increase mem_limit to 96m for the 32 MiB tmpfs write. Inspect the container state before replacing it. Run `native/compose apply` after editing.

Check with `native/compose verify`.
