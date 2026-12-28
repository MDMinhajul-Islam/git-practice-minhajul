# Summarize changed directories

Practice note · 2026-12-28 · Synthetic learning example

`git diff --dirstat=files,0` reports how changed files are distributed by directory, with no minimum percentage cutoff.

```sh
git diff --dirstat=files,0 HEAD~1 HEAD
```

Exercise: compare this view to a normal --stat summary in a repository with files changed in multiple directories. The files mode counts changed files instead of changed lines, so a large file does not automatically dominate.
