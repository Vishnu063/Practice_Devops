# INC-027 · Mixed DNS answers

Some customers still reach a retired endpoint after a DNS change. Restore service during cache expiry.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise



```bash
native/cloud start 27
# Investigate and repair using FIELD.md
native/cloud verify
native/cloud cleanup
```
