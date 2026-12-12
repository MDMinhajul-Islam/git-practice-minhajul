# Inspect a committed tree without opening files

```sh
git ls-tree --name-only HEAD
git ls-tree -r --name-only HEAD
```

The first lists the top-level tree entries. The recursive version lists the tracked leaf entries in that snapshot, not unstaged worktree files. Substitute a tag or commit ID to inspect an earlier tree without changing branches.

Exercise: create an untracked file locally and verify that it is absent from the committed listing.
