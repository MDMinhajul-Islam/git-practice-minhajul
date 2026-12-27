# Find the current directory relative to repository root

Practice note · 2026-12-27 · Synthetic learning example

When running a script in a nested directory, `git rev-parse --show-prefix` prints the directory prefix relative to the working-tree root.

```sh
git rev-parse --show-prefix
git rev-parse --show-toplevel
```

Exercise: run both at the repository root and then in an existing subdirectory. The first output is empty at the root; the second is an absolute root path. Both are read-only. Check exit status if running outside a checkout.
