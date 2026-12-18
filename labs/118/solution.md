# INC-118 · Example repair

Run from the repository root on a freshly injected fixture.

```bash
git -C .practice/repo rev-parse HEAD > .practice/revision
./lab verify
```

Review the before and after evidence using ./lab history. Explain why the change preserves the ticket constraints.
