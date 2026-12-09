# Stash inspection exercise

In a disposable clone, make a tracked edit and run `git stash push -m 'practice checkpoint'`. Inspect it with `git stash list` and `git stash show -p 'stash@{0}'`.

`git stash apply 'stash@{0}'` keeps the stash entry. Verify the restored edit before deciding whether to drop the stash; patches can conflict if the branch has changed.
