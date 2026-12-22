# Count integration points along a first-parent chain

```sh
git rev-list --first-parent --count HEAD
```

At merges, traversal continues only along the first parent, so this can be lower than the count across all reachable commits. Compare it with `git rev-list --count HEAD` in a repo with a non-fast-forward merge.
