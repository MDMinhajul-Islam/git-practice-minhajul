# Choose how much context a patch displays

Zero context produces compact output; five lines can make edits easier to understand. The option changes presentation, not the committed snapshots.

```sh
git diff -U0 HEAD~1 HEAD -- notes/example.md
git diff -U5 HEAD~1 HEAD -- notes/example.md
```

Exercise: pick a one-line edit and compare the hunk headers before and after adding more context.
