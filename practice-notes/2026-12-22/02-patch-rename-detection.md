# Review suspected file renames

```sh
git diff --find-renames --summary HEAD~1 HEAD
```

Git infers renames from similarity rather than storing rename events in the commit. Review the old and new paths to confirm the meaning of the reported change.
