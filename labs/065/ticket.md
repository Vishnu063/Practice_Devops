# INC-065 · Concurrent infrastructure runs

Two pipelines both acquire write access to the same environment. Keep a single shared state.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Local terraform_data objects stand in for cloud resources. Preserve the existing resource IDs.

```bash
native/terraform-lab start 65
# Investigate and repair using FIELD.md
native/terraform-lab verify
native/terraform-lab cleanup
```
