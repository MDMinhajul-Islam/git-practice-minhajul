# Compare rename detection thresholds

Rename detection infers relationships between added and deleted paths from similarity; the snapshot does not store a rename record. Choose a pair of revisions with an actual moved file.

```sh
git diff --name-status -M50% HEAD~1 HEAD
git diff --name-status -M90% HEAD~1 HEAD
```

Exercise: In a disposable repo, rename and heavily edit a document together, then compare the classifications.
