# Show commit metadata without the patch

Practice note · 2026-12-27 · Synthetic learning example

Combine `git show -s` with a format string to display selected metadata without a diff.

```sh
git show -s --format='%h | %ad | %s' --date=short HEAD
```

The abbreviated hash, author date and subject make a compact summary. Exercise: replace %ad with %cd to see the committer date. These timestamps can differ, particularly after history is rewritten.
