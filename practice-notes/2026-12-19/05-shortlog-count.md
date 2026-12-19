# Count commit authors in a known history range

```sh
git shortlog -s -n HEAD~5..HEAD
```

`-s` omits commit subjects and `-n` sorts by count. The range excludes the base and includes commits reachable from `HEAD` but not the base, so merges can add more than five commits.

Exercise: compare the sum of counts with `git rev-list --count HEAD~5..HEAD`.
