# INC-032 · Missing archive

Yesterday’s export disappeared from a versioned bucket. Recover revision 42 without losing history.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise



```bash
native/cloud start 32
# Investigate and repair using FIELD.md
native/cloud verify
native/cloud cleanup
```
