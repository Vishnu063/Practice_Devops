# INC-074 · Wrong environment selected

A staging job targets the production backend. Isolate both state and identity before allowing it.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Local terraform_data objects stand in for cloud resources. Preserve the existing resource IDs.

```bash
native/terraform-lab start 74
# Investigate and repair using FIELD.md
native/terraform-lab verify
native/terraform-lab cleanup
```
