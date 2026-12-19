# Inspect parents recorded by a commit

```sh
git show -s --format='%h parents: %p' HEAD
```

`-s` suppresses the patch; `%p` lists abbreviated parent IDs. A root commit has no parent, an ordinary commit has one, and a merge normally has at least two.

Exercise: compare an ordinary commit and a merge in a practice repo.
