# Inspect committed blob sizes without checkout

```sh
git ls-tree -rl HEAD -- practice-notes/
```

The long format includes each blob's uncompressed size in bytes. A tree entry has no blob size. This examines a committed snapshot, not unstaged edits.
