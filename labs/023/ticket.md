# INC-023 · Gateway timeouts at peak

Checkout returns 504 under peak load. Keep response time under 5 seconds with 100 requests.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise



```bash
native/cloud start 23
# Investigate and repair using FIELD.md
native/cloud verify
native/cloud cleanup
```
