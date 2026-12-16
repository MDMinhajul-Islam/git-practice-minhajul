# Summarize a commit range without combining patches

Shortstat prints totals for each displayed patch. Unlike diff between two snapshots, this can show repeated edits to the same file in different commits. Use a branch with three first-parent steps.

```sh
git log --shortstat --format='%h %s' HEAD~3..HEAD
```

Exercise: Find two opposite edits in your sandbox and compare per-commit stats with the net diff.
