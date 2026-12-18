# INC-114 · Example repair

Run from the repository root on a freshly injected fixture.

```bash
echo 'rollback 7' > .practice/helm.request
./lab verify
```

Review the before and after evidence using ./lab history. Explain why the change preserves the ticket constraints.
