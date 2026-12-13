# Inspect commit history in a fixed date window

Use an explicit time zone when reproducing a date window. Date selection in git log is based on the committer date, not the time changes appeared on the remote.

```sh
git log --since='2026-12-01T00:00:00+06:00' --until='2026-12-08T00:00:00+06:00' --format='%cI %h %s' main
```

Exercise: pick dates known to include a commit in your sandbox, then change the format to print both author and committer dates.
