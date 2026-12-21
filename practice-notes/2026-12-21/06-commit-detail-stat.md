# Read file statistics for one commit

```sh
git show --stat --oneline HEAD
```

This gives a compact commit header and per-file change statistics. It is a summary, not a substitute for reading a patch. For an ordinary non-merge commit, compare the summary with `git diff --stat HEAD^ HEAD`.
