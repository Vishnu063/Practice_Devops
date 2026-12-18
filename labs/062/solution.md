# Offline recovery example · 062

Run from repository root after gathering evidence.

```bash
./lab set selected=web
./lab inspect
./lab verify
```

Explain why this changes the observed policy matches. Native tracks use their own commands and resources.

## Extended recovery

Set ingress peer role to web. The default kind network does not enforce this policy. Verification inspects selectors.

Check with `native/k8s verify`.
