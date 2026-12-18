# INC-130 · Example repair

Run from the repository root on a freshly injected fixture.

```bash
echo '2 oncall' > .practice/alert
./lab verify
```

Review the before and after evidence using ./lab history. Explain why the change preserves the ticket constraints.
