# Read the mainline view of a merged branch

```sh
git log --first-parent --oneline main
```

At a merge, `--first-parent` follows only the first parent. A normal merge made on `main` shows as one integration point here, while commits reached only from the other parent are omitted.

Exercise: compare with `git log --oneline --graph main` in a disposable repo with a non-fast-forward merge.
