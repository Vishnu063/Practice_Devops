# INC-082 · One service failing

Checkout fails on one dependency path. Restore requests without disabling inventory checks.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Times and traffic volumes are simulated. For 91 and 100 also complete the four headings in .replay/report.md with at least 100 characters total.

```bash
native/replay start 82
# Investigate and repair using FIELD.md
native/replay verify
native/replay cleanup
```
