# Offline recovery example · 099

Run from repository root after gathering evidence.

```bash
./lab set minutes=10 dedup=on audit=on
./lab inspect
./lab verify
```

Explain why this changes the observed writes after replay. Native tracks use their own commands and resources.

## Extended recovery

Use the offline recovery values above in .replay/runbook.json. For 91 and 100 complete .replay/report.md with evidence, impact, mitigation and follow-up.

Check with `native/replay verify`.
