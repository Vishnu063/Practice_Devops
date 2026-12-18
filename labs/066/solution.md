# Offline recovery example · 066

Run from repository root after gathering evidence.

```bash
./lab set holder=none checked=71
./lab inspect
./lab verify
```

Explain why this changes the observed lock owner and live run. Native tracks use their own commands and resources.

## Extended recovery

Confirm run 71 terminated in scheduler.log. Remove only .tf-lab/runner.lock. This is a runner lock, not a real remote state lock.

Check with `native/terraform-lab verify`.
