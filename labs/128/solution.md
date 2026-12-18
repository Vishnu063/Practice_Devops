# INC-128 · Example repair

Run from the repository root on a freshly injected fixture.

```bash
cp .practice/recovery/guarded.sql .practice/migration.sql
./lab verify
```

Review the before and after evidence using ./lab history. Explain why the change preserves the ticket constraints.
