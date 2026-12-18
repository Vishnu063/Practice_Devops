# Offline recovery example · 071

Run from repository root after gathering evidence.

```bash
./lab set bound=i-73
./lab inspect
./lab verify
```

Explain why this changes the observed unmanaged object. Native tracks use their own commands and resources.

## Extended recovery

Inspect the saved snapshot. Restore the missing binding from snapshot into terraform.tfstate in this fixture. Real providers generally require import using the existing object ID.

Check with `native/terraform-lab verify`.
