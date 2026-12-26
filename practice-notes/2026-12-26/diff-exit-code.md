# Use diff status in scripts

Practice note · 2026-12-26 · Synthetic learning example

In a local practice checkout, `git diff --exit-code` uses status 0 when there are no differences and 1 when differences exist. Other errors can yield different codes.

```sh
git diff --exit-code -- notes.md
```

This compares the working tree with the index for that path. Use `git diff --cached --exit-code` to inspect staged differences instead. Exercise: edit a tracked scratch file, then check the return status without changing the repository. Do not interpret every nonzero status as a normal difference.
