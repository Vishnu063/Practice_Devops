# INC-072 · Runner-only failure

A Terraform validation passes on a workstation but fails in Jenkins. Keep the approved CLI version 1.7.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Local terraform_data objects stand in for cloud resources. Preserve the existing resource IDs.

```bash
native/terraform-lab start 72
# Investigate and repair using FIELD.md
native/terraform-lab verify
native/terraform-lab cleanup
```
