# Resolve a merge conflict

In a scratch repo, make two branches from the same commit. Change the same line to different text on each branch and commit each version. Merge one branch into the other.

Use `git status` to identify the conflicted file. Edit it to the intended final text, remove the conflict markers, stage the file, then run `git merge --continue`. If you want to cancel instead, run `git merge --abort` before committing the merge.
