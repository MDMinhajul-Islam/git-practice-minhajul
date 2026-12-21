# Read a committed file without checking it out

```sh
git show HEAD:README.md
```

The colon separates a revision from a path at that revision. This prints the historical blob and does not overwrite the working copy. Try with a path that actually exists in your scratch repo.
