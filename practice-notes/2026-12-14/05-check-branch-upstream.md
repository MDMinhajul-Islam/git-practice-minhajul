# Find the upstream configured for a branch

Upstream is a local tracking configuration, not a live remote status check. rev-parse fails if no upstream is configured for the current branch.

```sh
git rev-parse --abbrev-ref --symbolic-full-name '@{upstream}'
git branch -vv
```

Exercise: compare a fresh local topic branch without upstream and a branch already tracking a remote.
