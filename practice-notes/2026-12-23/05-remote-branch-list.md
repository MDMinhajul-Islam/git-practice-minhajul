# List cached remote-tracking branches and inspect staleness

```sh
git branch -r
```

This operates on local remote-tracking refs rather than querying a remote service. It may list branches removed on the server until refs are pruned by a fetch. Do not treat it as real-time server state.
