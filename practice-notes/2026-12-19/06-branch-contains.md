# Find local branches that include a commit

```sh
git branch --contains HEAD~1
```

A branch is listed when that commit is reachable from its tip, even if the tip is newer. Use `git branch -r --contains HEAD~1` for locally known remote-tracking refs, which may be stale.

Exercise: compare with `git branch --points-at HEAD~1` to distinguish containment from an exact tip match.
