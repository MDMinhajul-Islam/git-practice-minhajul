# Read a bounded commit set oldest first

```sh
git log -3 --reverse --oneline
```

Git selects up to three commits using its normal log traversal, then reverses their display. This does not select the three oldest commits in the repository.

Exercise: run without `--reverse` and compare the commit IDs.
