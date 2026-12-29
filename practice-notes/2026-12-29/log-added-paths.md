# Find commits that introduce paths

Practice note · 2026-12-29 · Synthetic learning example

The diff-filter A selects paths classified as added in the history diff.

```sh
git log --diff-filter=A --name-only --oneline main -- practice-notes/
```

Exercise: compare with a normal path-filtered log. Depending on rename detection, a renamed path may be classified as R instead of A. This is a history inspection tool, not a guarantee that a path never existed earlier on another branch.
