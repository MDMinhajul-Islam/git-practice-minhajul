# Find a shared branch base

Run `git merge-base main feature` to find a best common ancestor. In a simple two-branch exercise, inspect that commit with `git show --no-patch --oneline <sha>` and see where it appears in `git log --graph --oneline --all`.

When both branches have diverged, the base is older than either tip; that is why feature changes measured from the base differ from an endpoint comparison.
