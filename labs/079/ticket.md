# INC-079 · Log stream silent

The application continues writing local logs but the central index stopped updating.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Times and traffic volumes are simulated. For 91 and 100 also complete the four headings in .replay/report.md with at least 100 characters total.

```bash
native/replay start 79
# Investigate and repair using FIELD.md
native/replay verify
native/replay cleanup
```
