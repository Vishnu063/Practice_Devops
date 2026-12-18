# Offline recovery example · 098

Run from repository root after gathering evidence.

```bash
./lab set restore=15 lag=3
./lab inspect
./lab verify
```

Explain why this changes the observed modeled rto and rpo minutes. Native tracks use their own commands and resources.

## Extended recovery

Use the offline recovery values above in .replay/runbook.json. For 91 and 100 complete .replay/report.md with evidence, impact, mitigation and follow-up.

Check with `native/replay verify`.
