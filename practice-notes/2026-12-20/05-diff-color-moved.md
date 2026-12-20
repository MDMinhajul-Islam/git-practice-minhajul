# Spot moved text without hiding the patch

```sh
git diff --color=always --color-moved=blocks HEAD~1 HEAD
```

Moving a block still appears as a deletion and an addition in a patch. Color can help distinguish moved lines from new text when blocks are long enough to be detected.

Exercise: move a paragraph in a disposable repo and compare with ordinary color diff.
