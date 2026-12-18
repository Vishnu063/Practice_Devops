# INC-011 · Public instance unreachable

The bastion has a public address and an approved SSH rule. The operations subnet cannot reach it.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise



```bash
native/cloud start 11
# Investigate and repair using FIELD.md
native/cloud verify
native/cloud cleanup
```
