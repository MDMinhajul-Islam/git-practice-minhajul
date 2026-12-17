# Distinguish Git object types from paths

Commit, tree, blob and tag are object types. The path form resolves the object recorded in a snapshot; the commands do not read the corresponding worktree file.

```sh
git cat-file -t HEAD
git cat-file -t 'HEAD^{tree}'
git cat-file -t HEAD:notes/example.md
```

Exercise: substitute a tracked regular file and explain the difference between its blob and its enclosing tree.
