# INC-119 · Example repair

Run from the repository root on a freshly injected fixture.

```bash
echo 'tax=18 shipping=free' > .practice/repo/rules && git -C .practice/repo add rules && git -C .practice/repo commit -m 'Merge validated billing rules'
./lab verify
```

Review the before and after evidence using ./lab history. Explain why the change preserves the ticket constraints.
