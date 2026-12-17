# Filter a patch summary to newly added paths

The A filter selects additions. Disable rename detection here if you want an inferred rename to be represented as a deletion and addition instead.

```sh
git diff --name-only --diff-filter=A main...topic
git diff --no-renames --name-only --diff-filter=A main...topic
```

Exercise: compare the output for a topic that both renames a tracked file and adds a new one.
