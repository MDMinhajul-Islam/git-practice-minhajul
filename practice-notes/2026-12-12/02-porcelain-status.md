# Read status without depending on its prose

```sh
git status --porcelain=v1
git status --porcelain=v1 -z
```

The two status columns distinguish index changes from worktree changes for ordinary entries. A path with staged and unstaged modifications can have MM. For scripts that handle arbitrary filenames, select the NUL-delimited form and implement its rename rules rather than splitting lines on spaces.

Exercise: look at the status after staging one version of a scratch file, then editing it again.
