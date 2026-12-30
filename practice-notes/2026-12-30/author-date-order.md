# Compare date ordering in history views

```sh
git log --author-date-order --format='%h %ad %s' --date=short
```

Author-date order respects parent/child constraints: a parent is not shown before all its children and otherwise commits are ordered by author date. Author and committer dates may differ after a rebase or cherry-pick.

Use this view for understanding the original work chronology, but keep topological relationships in mind. The command does not change dates or rewrite history.
