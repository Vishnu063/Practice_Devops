# INC-094 · Monday slowdown

Every Monday from 09:00 to 09:20 UTC checkout slows. Keep both maintenance jobs but remove the overlap with peak 09:00–10:00.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Times and traffic volumes are simulated. For 91 and 100 also complete the four headings in .replay/report.md with at least 100 characters total.

```bash
native/replay start 94
# Investigate and repair using FIELD.md
native/replay verify
native/replay cleanup
```
