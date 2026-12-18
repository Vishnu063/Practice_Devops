# INC-089 · Cache loss overload

Redis is offline. Keep database traffic below 200 requests per second while serving at least 800 cached reads per second locally.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Times and traffic volumes are simulated. For 91 and 100 also complete the four headings in .replay/report.md with at least 100 characters total.

```bash
native/replay start 89
# Investigate and repair using FIELD.md
native/replay verify
native/replay cleanup
```
