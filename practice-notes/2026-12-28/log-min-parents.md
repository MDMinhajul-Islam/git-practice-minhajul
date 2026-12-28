# Identify merge commits by parent count

Practice note · 2026-12-28 · Synthetic learning example

A regular non-root commit has one parent; a merge commit has two or more. `git log --min-parents=2` displays only commits that meet that minimum.

```sh
git log --min-parents=2 --oneline main
```

Exercise: compare the result with `git log --merges --oneline main`. A squash commit normally has just one parent even if it represents many prior changes, so history topology and content integration are not identical.
