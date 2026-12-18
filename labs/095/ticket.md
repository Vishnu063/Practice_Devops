# INC-095 · Flash sale

Traffic jumped to 1000 requests per second. Serve 900 or more without exceeding 12 workers or overloading a worker.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise

Times and traffic volumes are simulated. For 91 and 100 also complete the four headings in .replay/report.md with at least 100 characters total.

```bash
native/replay start 95
# Investigate and repair using FIELD.md
native/replay verify
native/replay cleanup
```
