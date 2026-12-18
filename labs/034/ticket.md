# INC-034 · Lambda timeout

A VPC Lambda resolves the database hostname but never completes a connection on 5432.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise



```bash
native/cloud start 34
# Investigate and repair using FIELD.md
native/cloud verify
native/cloud cleanup
```
