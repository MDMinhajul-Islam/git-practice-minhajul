# Check whether a path is already in the index

```sh
git ls-files --error-unmatch -- notes/report.txt
git status --short -- notes/report.txt
```

The first check answers whether the path is known to the index. The second reports changes, so a clean tracked file can produce no status output. Adding a tracked path to an ignore rule does not remove it from the index.

Exercise: compare a clean tracked file, a new untracked file and an absent path. For automation, inspect the command's exit status rather than matching an English error message.
