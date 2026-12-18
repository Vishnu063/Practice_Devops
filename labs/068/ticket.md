# INC-068 · Database replacement proposed

A routine plan proposes replacing the production ledger. Retain database id ledger7 and block destruction.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Local terraform_data objects stand in for cloud resources. Preserve the existing resource IDs.

```bash
native/terraform-lab start 68
# Investigate and repair using FIELD.md
native/terraform-lab verify
native/terraform-lab cleanup
```
