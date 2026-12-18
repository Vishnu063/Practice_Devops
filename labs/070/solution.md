# Offline recovery example · 070

Run from repository root after gathering evidence.

```bash
./lab set version=17 tracked=3
./lab inspect
./lab verify
```

Explain why this changes the observed proposed duplicate creates. Native tracks use their own commands and resources.

## Extended recovery

Inspect lineage and serial of version17, then copy it to terraform.tfstate within the disposable directory.

Check with `native/terraform-lab verify`.
