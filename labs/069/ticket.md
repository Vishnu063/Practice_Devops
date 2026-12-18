# INC-069 · Partial apply

A network exists but the application tier failed during apply. Complete three resources without duplicating the network.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Local terraform_data objects stand in for cloud resources. Preserve the existing resource IDs.

```bash
native/terraform-lab start 69
# Investigate and repair using FIELD.md
native/terraform-lab verify
native/terraform-lab cleanup
```
