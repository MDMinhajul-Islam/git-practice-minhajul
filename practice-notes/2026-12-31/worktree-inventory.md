# List linked worktrees

Use `git worktree list --porcelain` to inspect checkouts belonging to one repository in a machine-readable format. Entries include worktree paths, checked-out commit IDs, and either a branch or detached state.

Before switching branches in a repository with multiple worktrees, inspect this list to understand why a branch might already be checked out elsewhere. Do not remove or prune a worktree just because it appears unfamiliar.

The list operation does not change any checkout.
