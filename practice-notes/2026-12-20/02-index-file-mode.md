# Read the mode Git stores in the index

```sh
git ls-files --stage -- practice-notes/
```

The columns give mode, blob ID, stage, and path. Stage 0 is the normal resolved index entry. Regular files commonly show mode `100644` or executable mode `100755`.

Exercise: compare one entry with its mode in `git ls-tree HEAD`.
