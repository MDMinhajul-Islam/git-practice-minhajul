# Inspect the last recorded changes to a small line range

Blame attributes the lines in the selected snapshot. It can point to a formatting commit and does not establish who first designed a feature.

```sh
git blame -L 1,12 HEAD -- notes/example.md
```

Exercise: pick a tracked file with at least twelve lines and inspect a reported commit with git show.
