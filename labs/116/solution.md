# INC-116 · Example repair

Run from the repository root on a freshly injected fixture.

```bash
sed -i 's@services/\*\*@src/**@' .practice/workflow.json
./lab verify
```

Review the before and after evidence using ./lab history. Explain why the change preserves the ticket constraints.
