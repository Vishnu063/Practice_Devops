# Offline recovery example · 072

Run from repository root after gathering evidence.

```bash
./lab set cli=1.7
./lab inspect
./lab verify
```

Explain why this changes the observed runner version. Native tracks use their own commands and resources.

## Extended recovery

Restore the version constraint >= 1.5.0 for this local runner.

Check with `native/terraform-lab verify`.
