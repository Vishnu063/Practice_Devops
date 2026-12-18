# INC-122 · Example repair

Run from the repository root on a freshly injected fixture.

```bash
printf 'revoke old\nrotate new\nrestrict-log\nreview trail\nmask\n' > .practice/response
./lab verify
```

Review the before and after evidence using ./lab history. Explain why the change preserves the ticket constraints.
