# Undo a published change

In a scratch clone, try `git revert <sha>` on a simple non-merge commit. Revert records a new commit that reverses the selected change rather than rewriting history.

Before reverting, inspect the change with `git show <sha>`. If a conflict interrupts the exercise, use `git revert --abort` to cancel the in-progress revert.
