# Find a common ancestor for review

```sh
git merge-base main topic
```

Git returns a best common ancestor of two refs. Compare that ancestor to `topic` to review the topic side. In unusual histories multiple best ancestors can exist; `--all` lists all of them.
