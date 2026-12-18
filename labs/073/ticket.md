# INC-073 · Resource rename

A refactor shows one destroy and one create for an unchanged server. Preserve identity.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Local terraform_data objects stand in for cloud resources. Preserve the existing resource IDs.

```bash
native/terraform-lab start 73
# Investigate and repair using FIELD.md
native/terraform-lab verify
native/terraform-lab cleanup
```
