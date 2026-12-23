# Read named refs next to commit IDs

```sh
git log -5 --oneline --decorate=full
```

Decorations show ref names pointing to particular commits, not all branches containing those commits. Full decoration keeps prefixes such as `refs/heads/`.
