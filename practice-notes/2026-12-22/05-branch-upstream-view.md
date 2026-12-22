# See the configured upstream for local branches

```sh
git for-each-ref --format='%(refname:short) %(upstream:short)' refs/heads/
```

An empty upstream field indicates that no upstream is resolved for that branch. This does not contact the remote; the output is based on locally stored refs and configuration.
