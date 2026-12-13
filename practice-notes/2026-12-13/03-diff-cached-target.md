# Compare staged content with a chosen baseline

Without an explicit revision, the cached diff uses HEAD. With a revision, it compares that tree with the index, so it can show changes already committed after the chosen baseline.

```sh
git diff --cached HEAD -- notes/example.md
git diff --cached HEAD~1 -- notes/example.md
```

Exercise: pick a tracked path modified in the most recent commit and compare the two outputs before staging anything else.
