# Label a snapshot relative to a release tag

```sh
git describe --tags --long HEAD
git log -1 --oneline
```

Where a suitable reachable tag exists, long output includes a tag, a commit count and an abbreviated object name. The count is not a calendar age. The tags flag includes lightweight tags as candidates, while the default considers annotated tags.

Exercise: run the commands in a tagged sandbox. Compare the label at the tag and at a later commit, and record the full SHA for any result that needs exact reproducibility.
