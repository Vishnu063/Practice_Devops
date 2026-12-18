# INC-098 · DR game day

Meet a 30-minute RTO and a 5-minute RPO. Include detection, restoration and DNS cutover in your estimate.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Times and traffic volumes are simulated. For 91 and 100 also complete the four headings in .replay/report.md with at least 100 characters total.

```bash
native/replay start 98
# Investigate and repair using FIELD.md
native/replay verify
native/replay cleanup
```
