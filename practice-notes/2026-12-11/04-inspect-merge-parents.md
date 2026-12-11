# Read a merge commit one parent at a time

Replace MERGE_SHA with a two-parent merge commit:

```sh
git show --no-patch --format='%h %P %s' MERGE_SHA
git diff MERGE_SHA^1 MERGE_SHA
git diff MERGE_SHA^2 MERGE_SHA
```

The first check prints the parents in order. Each diff compares a different parent snapshot with the final merge snapshot. Do not treat the second output as merely the inverse of the first: the parents can each contribute different changes.

Exercise: pick a sandbox merge with independent edits on both branches, then explain why a file appears in one parent comparison but not the other.
