# Offline recovery example · 055

Run from repository root after gathering evidence.

```bash
./lab set class_name=standard
./lab inspect
./lab verify
```

Explain why this changes the observed matching provisioner. Native tracks use their own commands and resources.

## Extended recovery

Delete only this disposable unbound claim with native/k8s kubectl delete pvc data --wait=false, correct storageClassName to standard and reapply after the old claim disappears. If blocked, remove the disposable catalog Deployment first. Never delete a bound production claim as a shortcut.

Check with `native/k8s verify`.
