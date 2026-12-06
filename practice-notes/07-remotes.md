# Inspect a remote without changing your files

Check the remote URL with `git remote -v`, then refresh the remote-tracking references with `git fetch origin`. Use `git log --oneline HEAD..origin/main` to list commits on the fetched main branch that are missing from your current branch.

Fetching does not merge remote changes into your worktree.
