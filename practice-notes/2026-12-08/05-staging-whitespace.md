# Check staged whitespace before committing

Use `git diff --cached --check` to check staged lines for whitespace errors such as trailing spaces. It does not inspect unstaged changes; for those, use `git diff --check`.

In a practice clone, add and stage a line with trailing spaces, run the check, then fix and stage the line again. Review the final patch before committing.
