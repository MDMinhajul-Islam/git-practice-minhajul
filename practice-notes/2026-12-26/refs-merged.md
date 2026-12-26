# Find branch tips reachable from a base

Practice note · 2026-12-26 · Synthetic learning example

`git for-each-ref --merged=main refs/heads/` lists local branch references whose tip commits are reachable from main.

```sh
git for-each-ref --merged=main --format='%(refname:short)' refs/heads/
```

Exercise: compare the output with `git branch --merged main`. This is a topology check, not an assessment of whether a branch is useful. A squash-merged branch may not be reachable even if equivalent changes exist. Inspect results rather than deleting branches automatically.
