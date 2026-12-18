# Offline recovery example · 068

Run from repository root after gathering evidence.

```bash
./lab set declared=ledger7 prevent_destroy=yes
./lab inspect
./lab verify
```

Explain why this changes the observed replacement proposed. Native tracks use their own commands and resources.

## Extended recovery

Restore ledger7. Keep prevent_destroy enabled. Confirm the plan is empty.

Check with `native/terraform-lab verify`.
