# INC-123 · Example repair

Run from the repository root on a freshly injected fixture.

```bash
sed -i 's/except Exception/except ValueError/' .practice/repo/parse.py && echo 'assert parse("bad") is None' >> .practice/repo/test_parse.py
./lab verify
```

Review the before and after evidence using ./lab history. Explain why the change preserves the ticket constraints.
