# Disable configured external diff helpers for a review

```sh
git diff --no-ext-diff --no-textconv HEAD~1 HEAD -- practice-notes/
```

These options select Git's internal diff and disable text-conversion filters. They can be useful for inspecting raw tracked content independently of local presentation tools. No files or settings are changed.
