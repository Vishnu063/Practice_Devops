# INC-062 · Policy rollout outage

After a policy update only frontend-to-API traffic fails. Keep the default deny rule.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Use the kind-specific instructions in [the field guide](../../FIELD.md). The workload is catalog. Some incidents use scaled limits, names or API objects.

```bash
native/k8s start 62
# Investigate and repair using FIELD.md
native/k8s verify
native/k8s cleanup
```
