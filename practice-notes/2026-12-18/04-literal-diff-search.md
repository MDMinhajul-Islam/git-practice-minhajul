# Find commits that change a string count

```sh
git log --oneline -S 'git status' -- practice-notes/
```

`-S` searches for changes in the number of occurrences of a string. If a commit moves a phrase within a file without changing its count, use `-G 'git status'` to search changed lines instead.

Exercise: in a disposable repo, edit a line containing the phrase without removing the phrase. Compare both searches.
