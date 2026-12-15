# Inspect Git's recorded file mode

Compare the committed mode with the staged mode. Regular files commonly appear as 100644 or 100755; Git is not storing the full filesystem permission mask.

```sh
git ls-tree HEAD -- scripts/example.sh
git ls-files --stage -- scripts/example.sh
```

Exercise: In a disposable checkout, stage an executable-bit change and compare the two entries before committing.
