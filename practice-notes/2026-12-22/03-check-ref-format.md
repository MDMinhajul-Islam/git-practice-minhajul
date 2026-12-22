# Validate a proposed branch name safely

```sh
git check-ref-format --branch feature/notes
```

The command checks syntax for a possible branch name and does not create the branch. Test invalid names in a scratch shell and compare their exit statuses.
