# Inspect local reference movements

```sh
git reflog show -5 --date=iso HEAD
```

A reflog records movements of a local reference, including checkouts. It is not the commit graph and is not shared simply by pushing. Entries can expire, so do not rely on reflogs as permanent backups.
