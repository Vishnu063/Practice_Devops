# INC-067 · Manual infrastructure change

A plan changes an approved private web rule after an emergency edit. Reconcile to port 443.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Local terraform_data objects stand in for cloud resources. Preserve the existing resource IDs.

```bash
native/terraform-lab start 67
# Investigate and repair using FIELD.md
native/terraform-lab verify
native/terraform-lab cleanup
```
