# Read an old file without switching branches

```sh
git log --oneline -- docs/example.md
git show HEAD:docs/example.md
git show HEAD~1:docs/example.md
```

Run these from the repository root and substitute a tracked path. The colon form reads the snapshot stored in that commit; it does not read the worktree. A path that did not exist in the chosen commit yields an error rather than an empty file.

Exercise: change a line locally and compare your editor with `git show HEAD:path`. Confirm that Git leaves your local edit alone.
