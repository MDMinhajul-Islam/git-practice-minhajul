# Compare diff output without rename detection

Practice note · 2026-12-29 · Synthetic learning example

Rename detection is a presentation decision based on similarity, not extra information permanently stored in a commit.

```sh
git diff --no-renames --name-status HEAD~1 HEAD
```

Exercise: compare with `git diff -M --name-status HEAD~1 HEAD` on an existing rename. With rename detection disabled, a rename is generally shown as a removal and addition instead. Neither command changes the commits.
