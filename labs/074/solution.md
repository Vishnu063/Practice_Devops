# Offline recovery example · 074

Run from repository root after gathering evidence.

```bash
./lab set key=stage role=stage guard=on
./lab inspect
./lab verify
```

Explain why this changes the observed target state and identity. Native tracks use their own commands and resources.

## Extended recovery

Change local environment to stage and keep the precondition.

Check with `native/terraform-lab verify`.
