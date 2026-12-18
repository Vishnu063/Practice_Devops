# Offline recovery example · 089

Run from repository root after gathering evidence.

```bash
./lab set local_hits=850 attempts=1
./lab inspect
./lab verify
```

Explain why this changes the observed database calls per second. Native tracks use their own commands and resources.

## Extended recovery

Use the offline recovery values above in .replay/runbook.json. For 91 and 100 complete .replay/report.md with evidence, impact, mitigation and follow-up.

Check with `native/replay verify`.
