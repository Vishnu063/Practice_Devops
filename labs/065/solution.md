# Offline recovery example · 065

Run from repository root after gathering evidence.

```bash
./lab set locking=on
./lab inspect
./lab verify
```

Explain why this changes the observed admitted writers. Native tracks use their own commands and resources.

## Extended recovery

Set lock-policy to -lock=true. This checks runner policy only, not concurrent processes.

Check with `native/terraform-lab verify`.
