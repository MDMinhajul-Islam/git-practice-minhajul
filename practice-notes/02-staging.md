# Stage only what you want to commit

1. Review unstaged changes with `git diff`.
2. Use `git add -p` to stage selected hunks from tracked files.
3. Review the next commit with `git diff --cached`.

To unstage a file while keeping your edits, use `git restore --staged -- path/to/file`. For a new file, stage it explicitly with `git add -- path/to/file`.
