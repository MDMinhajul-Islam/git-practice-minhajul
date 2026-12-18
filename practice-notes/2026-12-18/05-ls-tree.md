# List files as stored in an earlier commit

```sh
git ls-tree -r --name-only HEAD~1 -- practice-notes/
```

This reads paths from the historical tree, not the index or the working directory. A local untracked file cannot appear in the result.

Exercise: compare the result with the same command at `HEAD` to identify notes introduced in the most recent commit.
