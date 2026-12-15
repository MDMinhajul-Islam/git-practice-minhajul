# Test the ancestry of a branch tip

Exit status 0 means the first commit is an ancestor of the second; 1 means it is not. Other nonzero outcomes can indicate errors, so don't label every failure as divergence.

```sh
git merge-base --is-ancestor HEAD~1 HEAD
```

Exercise: On a branch with at least two commits, reverse the two revisions and check the exit status.
