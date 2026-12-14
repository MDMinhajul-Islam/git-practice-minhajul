# See history simplification on a path

A path-limited log can simplify merge history. Full history walks more parent edges, which can help show changes on merged branches.

```sh
git log --oneline main -- notes/example.md
git log --full-history --oneline main -- notes/example.md
```

Exercise: compare the outputs using a path touched both before and during a sandbox merge.
