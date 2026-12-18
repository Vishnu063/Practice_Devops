# INC-075 · Green dashboards during outage

Customers cannot complete checkout. The on-call dashboard still reports 100 percent availability. Restore and cover checkout.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Times and traffic volumes are simulated. For 91 and 100 also complete the four headings in .replay/report.md with at least 100 characters total.

```bash
native/replay start 75
# Investigate and repair using FIELD.md
native/replay verify
native/replay cleanup
```
