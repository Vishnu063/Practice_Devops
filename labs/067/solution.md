# Offline recovery example · 067

Run from repository root after gathering evidence.

```bash
./lab set observed=443
./lab inspect
./lab verify
```

Explain why this changes the observed plan before and after. Native tracks use their own commands and resources.

## Extended recovery

Inspect the port diff and run terraform -chdir=.tf-lab apply to reconcile the in-place input.

Check with `native/terraform-lab verify`.
