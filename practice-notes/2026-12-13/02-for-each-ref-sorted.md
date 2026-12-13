# List local branches by the date on their tip commits

This limits the query to local branch refs and sorts newest committer date first. It does not tell you when the branch itself was created.

```sh
git for-each-ref --sort=-committerdate --format='%(committerdate:short) %(refname:short)' refs/heads
```

Exercise: create a branch pointing at an older commit in a disposable checkout and compare its listing with the branch creation time.
