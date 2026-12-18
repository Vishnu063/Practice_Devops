# INC-117 · Example repair

Run from the repository root on a freshly injected fixture.

```bash
git -C .practice/repo revert --no-edit HEAD~1
./lab verify
```

Review the before and after evidence using ./lab history. Explain why the change preserves the ticket constraints.
