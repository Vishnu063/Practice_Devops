# INC-017 · Domain fails inside VPC

Clients reach 10.4.0.12 directly. The service hostname fails inside the application VPC.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise



```bash
native/cloud start 17
# Investigate and repair using FIELD.md
native/cloud verify
native/cloud cleanup
```
