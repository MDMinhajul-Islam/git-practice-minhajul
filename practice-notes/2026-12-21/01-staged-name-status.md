# Preview which paths the next commit would change

```sh
git diff --cached --name-status
```

This compares the index with `HEAD`, not the working tree. An unstaged edit to an already staged file is not shown here. Compare `git diff --name-status` to see the unstaged side.
