# List files changed by a particular ordinary commit

```sh
git show --format= --name-status HEAD
```

The empty format hides the commit header, retaining names and statuses. A merge may require an explicit parent or merge-diff option for a useful comparison. Use `git diff HEAD^ HEAD --name-status` for a first-parent comparison.
