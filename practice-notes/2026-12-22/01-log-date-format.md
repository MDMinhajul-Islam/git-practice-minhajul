# Inspect both author and committer dates

```sh
git log -3 --format='%h %aI %cI %s'
```

`%aI` is the author date in strict ISO format and `%cI` is the committer date. They may legitimately differ after history is rewritten. Do not infer when a push happened from either timestamp.
