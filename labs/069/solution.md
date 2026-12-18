# Offline recovery example · 069

Run from repository root after gathering evidence.

```bash
./lab set instances=2 quota=2
./lab inspect
./lab verify
```

Explain why this changes the observed missing instances. Native tracks use their own commands and resources.

## Extended recovery

Raise the local quota to 2 and copy .tf-lab/snapshot back to .tf-lab/terraform.tfstate to restore the original second worker binding. This fixture models a missing binding after an interruption.

Check with `native/terraform-lab verify`.
