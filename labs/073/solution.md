# Offline recovery example · 073

Run from repository root after gathering evidence.

```bash
./lab set moved_to=web
./lab inspect
./lab verify
```

Explain why this changes the observed address mapping valid. Native tracks use their own commands and resources.

## Extended recovery

Run terraform -chdir=.tf-lab state mv terraform_data.api terraform_data.web and verify identity.

Check with `native/terraform-lab verify`.
