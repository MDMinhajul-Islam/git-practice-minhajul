# Inspect untracked paths that obstruct tracked paths

```sh
git ls-files -k
```

The killed listing identifies untracked files that occupy paths in conflict with tracked destinations, for example a file blocking a directory that Git needs. A clean sandbox typically produces no output.

This is a diagnostic only, not a removal command. Inspect any reported path and preserve the user's data before attempting a checkout that could require a path change.
