# Offline recovery example · 060

Run from repository root after gathering evidence.

```bash
./lab set a=2 b=2 c=2
./lab inspect
./lab verify
```

Explain why this changes the observed node skew. Native tracks use their own commands and resources.

## Extended recovery

Remove nodeSelector. Add topologySpreadConstraints to the pod spec with maxSkew 1, topologyKey kubernetes.io/hostname, whenUnsatisfiable DoNotSchedule and labelSelector.matchLabels.app catalog. Verify the distribution after rollout.

Check with `native/k8s verify`.
