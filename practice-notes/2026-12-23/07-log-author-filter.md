# Filter log entries without changing history

```sh
git log --oneline --author='Example Reviewer'
```

The filter matches the author header, not the committer or reviewer trailers. It is a regular-expression filter. It limits displayed history but does not change any commit.
