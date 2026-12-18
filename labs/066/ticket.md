# INC-066 · Stale deployment lock

The infrastructure job is blocked. Scheduler history shows run 71 terminated. Confirm ownership before release.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Local terraform_data objects stand in for cloud resources. Preserve the existing resource IDs.

```bash
native/terraform-lab start 66
# Investigate and repair using FIELD.md
native/terraform-lab verify
native/terraform-lab cleanup
```
