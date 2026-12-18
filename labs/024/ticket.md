# INC-024 · Instance replacement loop

The group terminates healthy new servers before they finish initialization.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise



```bash
native/cloud start 24
# Investigate and repair using FIELD.md
native/cloud verify
native/cloud cleanup
```
