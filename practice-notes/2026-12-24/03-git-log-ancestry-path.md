# Inspect history restricted to an ancestor path

```sh
git log --oneline --ancestry-path HEAD~3..HEAD
```

This filters commits in the selected range to those lying on a relevant ancestry path. It is different from simply looking at a three-dot symmetric difference, and a linear history may show no difference from the default log.
