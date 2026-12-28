# Detect whether Git commands are in a working tree

Practice note · 2026-12-28 · Synthetic learning example

`git rev-parse --is-inside-work-tree` prints true when the current directory is within a Git working tree.

```sh
git rev-parse --is-inside-work-tree
```

Exercise: run it inside a normal scratch repository and then in an unrelated directory. Outside any repository it normally fails with a nonzero status; check both the status and output if using it in scripts. A Git directory and a working tree are distinct concepts.
