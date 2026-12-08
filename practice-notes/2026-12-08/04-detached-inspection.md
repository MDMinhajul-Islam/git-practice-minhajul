# Inspect an older revision without moving a branch

In a clean practice clone, run `git switch --detach <sha>` and inspect the old revision. `git status --short --branch` indicates that HEAD has no named branch attached. Return with `git switch main`.

If you intentionally create work while detached, run `git switch -c practice/keep-work` before switching away so that work has a branch name.
