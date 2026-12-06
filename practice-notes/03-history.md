# Read the history

Use `git log --oneline --graph --decorate -12` to see recent history and branch labels. Inspect one commit with `git show <sha>`, or list its changed paths with `git show --stat <sha>`.

Exercise: Find the commit that last changed a file using `git log -1 -- path/to/file`, then inspect that commit.
