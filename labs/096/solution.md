# Offline recovery example · 096

Run from repository root after gathering evidence.

```bash
./lab set timeout_ms=1000 attempts=1 fallback=pending key=on
./lab inspect
./lab verify
```

Explain why this changes the observed worst case blocking ms. Native tracks use their own commands and resources.

## Extended recovery

Use the offline recovery values above in .replay/runbook.json. For 91 and 100 complete .replay/report.md with evidence, impact, mitigation and follow-up.

Check with `native/replay verify`.
