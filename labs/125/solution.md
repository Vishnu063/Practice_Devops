# INC-125 · Example repair

Run from the repository root on a freshly injected fixture.

```bash
printf 'dev dev-reader\nstage stage-reader\nprod prod-reader\n' > .practice/bindings
./lab verify
```

Review the before and after evidence using ./lab history. Explain why the change preserves the ticket constraints.
