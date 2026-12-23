# Compare an unstaged file with its index version

```sh
git diff -- practice-notes/
```

Without an explicit revision or `--cached`, the diff compares the index with the working tree for tracked paths. New untracked files are not included. Compare with `git diff HEAD -- practice-notes/` to include staged tracked changes too.
