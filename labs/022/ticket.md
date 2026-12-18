# INC-022 · Intermittent bad gateway

One in three requests returns 502. All three targets pass HTTP health checks.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise



```bash
native/cloud start 22
# Investigate and repair using FIELD.md
native/cloud verify
native/cloud cleanup
```
