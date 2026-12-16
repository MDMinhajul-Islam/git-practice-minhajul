# Resolve a short commit abbreviation before sharing it

The short form is convenient in a local log. Use the full ID for reproducibility; a known abbreviation can become ambiguous as more objects appear.

```sh
git rev-parse --short HEAD
git rev-parse --verify 'HEAD^{commit}'
```

Exercise: Compare the short output with the full ID, then resolve that short value back to a commit.
