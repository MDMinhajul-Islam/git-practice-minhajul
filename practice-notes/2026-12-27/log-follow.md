# Trace a file through renames

Practice note · 2026-12-27 · Synthetic learning example

`git log --follow -- path` follows a single file backward across detected renames.

```sh
git log --follow --oneline -- practice.md
```

Run this against a tracked scratch file with a known rename and compare it with the same log without --follow. The analysis uses rename detection, so heavily rewritten files may not be recognized as the same. Use one path at a time.
