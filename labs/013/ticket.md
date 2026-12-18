# INC-013 · Cross-subnet API timeout

Web can send requests to the API on 8443. The TCP handshake never completes.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise



```bash
native/cloud start 13
# Investigate and repair using FIELD.md
native/cloud verify
native/cloud cleanup
```
