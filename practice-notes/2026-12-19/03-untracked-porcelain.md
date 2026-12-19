# Separate untracked files from tracked changes

```sh
git status --porcelain=v1 --untracked-files=all
```

A line starting with `??` is untracked, not staged. For tracked paths, the first column describes the index and the second the working tree. For scripts that consume paths, use `-z` and parse NUL separators.

Exercise: create a scratch note in a disposable repo and identify its two-character status.
