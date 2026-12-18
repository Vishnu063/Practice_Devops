# Offline recovery example · 058

Run from repository root after gathering evidence.

```bash
./lab set controller=running finalizers=0
./lab inspect
./lab verify
```

Explain why this changes the observed pending cleanup callbacks. Native tracks use their own commands and resources.

## Extended recovery

Check the retired ConfigMap disk field first. Only in this fake-controller lab, after confirming detached, run native/k8s kubectl patch cm retired --type=merge -p '{"metadata":{"finalizers":[]}}'. Do not reapply the retired object.

Check with `native/k8s verify`.
