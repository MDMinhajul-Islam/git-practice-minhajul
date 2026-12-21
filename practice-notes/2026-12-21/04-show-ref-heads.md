# List local branch refs with their full names

```sh
git show-ref --heads
```

This lists each local branch tip as an object ID and a `refs/heads/` name, regardless of which branch is checked out. Compare with `git branch --show-current`, which may be blank if HEAD is detached.
