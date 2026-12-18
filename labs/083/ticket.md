# INC-083 · Orders timeout after replacement

Static pages load after EC2 replacement. Database-backed pages hang. Keep RDS private.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise



```bash
native/cloud start 83
# Investigate and repair using FIELD.md
native/cloud verify
native/cloud cleanup
```
