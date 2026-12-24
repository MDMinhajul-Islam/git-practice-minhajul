# Read mode and creation summaries with statistics

```sh
git diff --compact-summary HEAD~1 HEAD
```

The compact summary includes special metadata such as new/deleted files or mode changes alongside the diffstat. It does not show the actual modified lines. Use an ordinary patch to inspect the edits.
