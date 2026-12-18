# Offline recovery example · 037

Run from repository root after gathering evidence.

```bash
./lab set command=serve
./lab inspect
./lab verify
```

Explain why this changes the observed process exit code. Native tracks use their own commands and resources.

## Extended recovery

Restore the command array to ["httpd","-f","-p","8080","-h","/www"]. Run `native/compose apply` after editing.

Check with `native/compose verify`.
