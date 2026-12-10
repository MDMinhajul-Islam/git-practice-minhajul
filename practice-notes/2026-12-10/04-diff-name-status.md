# Scan the names and types of changes

```sh
git diff --name-status
git diff --cached --name-status
```

The first compares unstaged tracked content with the index. The second compares staged content with HEAD. Typical statuses include A for added, M for modified, and D for deleted. Untracked files do not appear in either diff; look at `git status --short` too.

Exercise: stage a new file, edit a tracked file without staging it, and leave a third file untracked. Predict where each appears before running the commands.
