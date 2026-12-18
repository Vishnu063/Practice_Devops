# Delivery recovery

Inspect both diffs first. In the fresh fixture the older of the two changes introduced the dummy token, floating tag and missing runtime user. The later commit retains compatibility work. Revert only the earlier change using a new commit.

```bash
git -C .delivery log -p -2
git -C .delivery -c user.name=Operator -c user.email=operator@example.invalid revert --no-edit HEAD~1
native/delivery verify
```

A revert leaves history intact. A genuine exposed credential would require immediate revocation and a separate incident response.
