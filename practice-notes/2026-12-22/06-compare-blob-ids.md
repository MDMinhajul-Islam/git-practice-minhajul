# Check whether two revisions store identical file content

```sh
git rev-parse HEAD:README.md
git rev-parse HEAD~1:README.md
```

Use an existing committed path in your practice repo. Equal blob IDs identify the same stored content. File modes and paths are recorded in trees separately, so blob equality alone does not prove all metadata is unchanged.
