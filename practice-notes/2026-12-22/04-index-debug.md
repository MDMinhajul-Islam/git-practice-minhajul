# Inspect cached index metadata

```sh
git ls-files --debug -- practice-notes/
```

The index contains cached filesystem metadata for paths. The debug output is intended for inspection, not a stable interchange format. For scripts requiring entries and modes, use documented porcelain or `--stage` formats.
