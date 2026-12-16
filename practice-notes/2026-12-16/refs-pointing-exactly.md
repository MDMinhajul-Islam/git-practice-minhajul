# List refs that point at a commit, not descendants

The direct-ref check differs from containment: containment also counts branch tips whose history includes HEAD. Annotated tags can appear via their peeled target.

```sh
git for-each-ref --points-at HEAD --format='%(refname)' refs/heads refs/tags
git branch --contains HEAD
```

Exercise: In a disposable checkout, compare both queries for an older commit with a later branch tip.
