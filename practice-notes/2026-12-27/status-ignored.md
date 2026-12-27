# Inspect ignored paths alongside untracked paths

Practice note · 2026-12-27 · Synthetic learning example

`git status --short --ignored` includes ignored paths, helping explain why a scratch file is not proposed for tracking.

```sh
git status --short --ignored
```

Ignored entries are labeled !! and untracked entries ?? in short output. Exercise: compare the two categories on a local sandbox. Already tracked files are not made ignored merely by matching an ignore pattern. This command does not stage any file.
