# Offline recovery example · 063

Run from repository root after gathering evidence.

```bash
./lab set override=v9
./lab inspect
./lab verify
```

Explain why this changes the observed rendered tag. Native tracks use their own commands and resources.

## Extended recovery

Set build to v9 in .kind-lab/values.yaml and apply. The chart exposes the build through an environment variable.

Check with `native/k8s verify`.
