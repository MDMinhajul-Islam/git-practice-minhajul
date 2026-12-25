# Inspect graph edges in a bounded history view

```sh
git rev-list --parents --max-count=5 HEAD
```

Each line begins with a commit ID followed by its parents. A root has no listed parents. The output limit restricts commits printed, not whether their parent IDs can appear.
