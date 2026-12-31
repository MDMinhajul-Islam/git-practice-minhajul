# Filter a comparison to deleted paths

Review removed tracked paths between two known revisions:

```sh
git diff --name-status --diff-filter=D HEAD~1 HEAD
```

A D entry is a deleted path in the chosen comparison. The filter is case-sensitive: uppercase D includes deletions. A rename detected by Git may show as R in an unfiltered comparison rather than D.

Check the unfiltered comparison as well before concluding that a file disappeared. This example requires at least two commits.
