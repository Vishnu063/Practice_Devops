# INC-035 · Unexpected IAM denial

A user has an explicit Allow for a permitted staging action. The request still fails. Keep production blocked.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise



```bash
native/cloud start 35
# Investigate and repair using FIELD.md
native/cloud verify
native/cloud cleanup
```
