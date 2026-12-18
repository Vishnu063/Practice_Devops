# INC-092 · Monthly SLO threatened

A 30-day month has 40 minutes of downtime against 99.9 percent. Record remaining minutes and block a risky 5-minute change if needed.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Times and traffic volumes are simulated. For 91 and 100 also complete the four headings in .replay/report.md with at least 100 characters total.

```bash
native/replay start 92
# Investigate and repair using FIELD.md
native/replay verify
native/replay cleanup
```
