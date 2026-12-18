# INC-088 · Failover reconnect failure

The RDS writer changed. Existing application clients keep connecting to a read-only node.

Report impact, observations before and after the fix, a rollback option and one prevention measure. Explain how you would distinguish a competing cause.

## Extended exercise



```bash
native/cloud start 88
# Investigate and repair using FIELD.md
native/cloud verify
native/cloud cleanup
```
