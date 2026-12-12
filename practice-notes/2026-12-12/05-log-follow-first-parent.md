# Follow an integration branch through its first parents

```sh
git log --oneline --first-parent main
git log --oneline main
```

The first view follows only the first parent at merges, which often makes the integration history easier to scan. The second view also walks merged side history. A squash merge is a new ordinary commit, so this view cannot recreate the original branch commits from it.

Exercise: compare the two views after a merge commit in a sandbox, and identify the side-branch work omitted in the first view.
