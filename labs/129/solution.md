# INC-129 · Example repair

Run from the repository root on a freshly injected fixture.

```bash
echo 'snapshot 82' > .practice/replay-target
./lab verify
```

Review the before and after evidence using ./lab history. Explain why the change preserves the ticket constraints.
