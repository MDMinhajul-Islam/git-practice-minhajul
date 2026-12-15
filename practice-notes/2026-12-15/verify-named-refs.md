# Check whether a specific tag or branch exists

Use a fully qualified ref name instead of an ambiguous short name. A missing ref gives a nonzero exit, even when a ref with the same suffix exists elsewhere.

```sh
git show-ref --verify -- refs/heads/main
git show-ref --verify -- refs/tags/main
```

Exercise: Create a scratch branch and tag with the same short name in a disposable repository and verify both.
