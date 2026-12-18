# Read numeric diff statistics

```sh
git diff --numstat HEAD~1 HEAD -- practice-notes/
```

Columns show lines added, lines deleted, and the path. A binary change uses `-` in both count columns rather than claiming zero lines changed.

Exercise: compare with `git diff --shortstat HEAD~1 HEAD -- practice-notes/` and identify what the summary omits.
