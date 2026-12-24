# Find a reachable tag for a revision

```sh
git describe --tags --always HEAD
```

With `--tags`, lightweight tags are considered as well as annotated tags. If no suitable tag is found, `--always` returns an abbreviated object ID. This result describes reachable history, not the newest tag on another branch.
