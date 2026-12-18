Inside the disposable repository, check the diff and history, then run

```bash
printf 'workers=4\ntimeout=30\n' > app && git add app && git commit -qm resolve
```
