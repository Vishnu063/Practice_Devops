# Offline recovery example · 079

Run from repository root after gathering evidence.

```bash
./lab set tail=/var/log/api.log
./lab inspect
./lab verify
```

Explain why this changes the observed tracked file. Native tracks use their own commands and resources.

## Extended recovery

Use the offline recovery values above in .replay/runbook.json. For 91 and 100 complete .replay/report.md with evidence, impact, mitigation and follow-up.

Check with `native/replay verify`.
