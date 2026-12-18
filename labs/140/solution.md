Inside the disposable repository, check the diff and history, then run

```bash
git cherry-pick "$(git reflog --format='%H %gs' | awk '/commit: Repair timeout/{print $1;exit}')"
```
