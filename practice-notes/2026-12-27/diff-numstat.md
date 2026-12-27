# Read line-change counts

Practice note · 2026-12-27 · Synthetic learning example

The `git diff --numstat` form describes a patch in a machine-friendly tabular format: added lines, deleted lines and the path.

```sh
git diff --numstat HEAD~1 HEAD
```

Exercise: compare this output with `git diff --stat HEAD~1 HEAD` in a scratch repository. Binary changes use a dash instead of a numeric count. For scripts, consider `-z` and parse NUL-delimited path records carefully, including rename records; ordinary line splitting cannot safely handle every filename.
