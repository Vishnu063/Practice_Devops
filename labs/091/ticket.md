# INC-091 · Overnight P1

At 02:00 all checkout requests fail after release 42. Restore the known-good build, appoint a lead and send an update within 15 simulated minutes.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Times and traffic volumes are simulated. For 91 and 100 also complete the four headings in .replay/report.md with at least 100 characters total.

```bash
native/replay start 91
# Investigate and repair using FIELD.md
native/replay verify
native/replay cleanup
```
