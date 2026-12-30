# Read selected configuration keys

```sh
git config --local --get-regexp '^branch\..*\.remote$'
```

Run this inside a repository. The regular expression asks for local branch remote settings only. This is useful when diagnosing which remote a local branch is configured to track.

An empty result may mean no matching local settings are defined. Use git branch -vv to inspect branch tracking. Avoid printing all configuration values into public logs because other entries may contain sensitive URLs or credentials.
