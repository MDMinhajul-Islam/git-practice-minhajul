# List tags in version order

```sh
git tag --list 'v*' --sort=-version:refname
```

Version sorting places `v1.10` above `v1.9` in descending order. It sorts names, not dates; do not use this to infer creation time or full semantic-version precedence.
