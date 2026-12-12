# Read the commit a tag actually references

Use an existing tag named v1 in a sandbox, or replace that label.

```sh
git cat-file -t refs/tags/v1
git rev-parse 'refs/tags/v1^{commit}'
```

An annotated tag has a tag object, while a lightweight tag commonly points directly to a commit. The second command resolves to the commit in both cases when possible. If a tag points at a noncommit object, Git reports an error.

Exercise: compare a lightweight and annotated tag that name the same commit.
