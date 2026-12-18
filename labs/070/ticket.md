# INC-070 · Lost remote state

The backend key is missing. Three live resources must be retained. Backup version 17 is available.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Local terraform_data objects stand in for cloud resources. Preserve the existing resource IDs.

```bash
native/terraform-lab start 70
# Investigate and repair using FIELD.md
native/terraform-lab verify
native/terraform-lab cleanup
```
