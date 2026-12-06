# Practice a feature branch

In a disposable clone with a clean worktree, run `git switch -c practice/branch-demo`. Edit a file, stage it and commit it. Switch back with `git switch main`, then use `git merge --ff-only practice/branch-demo`.

A fast-forward moves the target branch to the newer commit without creating a merge commit. The command refuses if the branches have diverged.
