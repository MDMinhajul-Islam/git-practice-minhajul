# Inspect a commit's file and line counts

A numstat view summarizes additions and deletions per path without displaying the patch. Binary files show dashes instead of numeric line counts.

```sh
git show --format=short --numstat HEAD
```

Exercise: use a synthetic commit containing both Markdown and a small binary fixture and interpret the two entries.
