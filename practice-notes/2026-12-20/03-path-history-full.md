# See how merges affect path-limited history

```sh
git log --oneline --full-history -- practice-notes/
```

A path filter lets Git simplify parts of history. `--full-history` makes Git walk all parents of merges rather than pruning a side just because one parent matches the merge for the given path.

Exercise: compare against the default path-limited log in a repo with a merge.
