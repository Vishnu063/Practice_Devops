# Offline recovery example · 050

Run from repository root after gathering evidence.

```bash
./lab set backend=web
./lab inspect
./lab verify
```

Explain why this changes the observed resolved backend. Native tracks use their own commands and resources.

## Extended recovery

Reference catalog as the Ingress backend. Verification checks the resource and backend, without an external controller.

Check with `native/k8s verify`.
