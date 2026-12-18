# Offline recovery example · 038

Run from repository root after gathering evidence.

```bash
./lab set target=8080
./lab inspect
./lab verify
```

Explain why this changes the observed forwarding chain. Native tracks use their own commands and resources.

## Extended recovery

Point the dynamic loopback mapping at container port 8080. Run `native/compose apply` after editing.

Check with `native/compose verify`.
