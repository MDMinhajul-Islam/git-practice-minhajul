# Select log entries with a date boundary

```sh
git log --oneline --since='2026-12-01T00:00:00+00:00' --until='2026-12-02T00:00:00+00:00'
```

Explicit offsets avoid accidental dependence on local timezone. Log date filtering is based on commit time, not the time a remote received a push. Do not use this as an audit of exact push times.
