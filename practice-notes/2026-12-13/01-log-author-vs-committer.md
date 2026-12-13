# Inspect author and committer dates separately

A commit can store different author and committer metadata, for example when a patch is reapplied. Neither date should be assumed to be the time a branch was pushed.

```sh
git log -1 --format='author: %aI%ncommitter: %cI%nsha: %H'
```

Exercise: inspect an ordinary commit and a cherry-picked commit in a disposable repository. Compare dates with any remote event separately.
