# INC-071 · Existing server adoption

A plan proposes creating a duplicate of instance i-73. Preserve the existing server.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Local terraform_data objects stand in for cloud resources. Preserve the existing resource IDs.

```bash
native/terraform-lab start 71
# Investigate and repair using FIELD.md
native/terraform-lab verify
native/terraform-lab cleanup
```
