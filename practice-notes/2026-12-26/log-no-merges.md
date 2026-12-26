# Review non-merge commits

Practice note · 2026-12-26 · Synthetic learning example

`git log --no-merges --oneline main` excludes commits that have multiple parents from the displayed history.

```sh
git log --no-merges --oneline -n 10 main
```

Exercise: compare with the unfiltered log on a repository containing a merge. Commits brought into the branch by merging can still appear; this option hides merge commits themselves, not their ancestors. It is a read-only history filter.
