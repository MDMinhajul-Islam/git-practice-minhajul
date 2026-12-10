# Find why a string appeared or disappeared

```sh
git log -p -S 'legacy_limit' -- docs/config.md
git log -p -G 'legacy_limit' -- docs/config.md
```

With `-S`, Git looks for a change in the number of occurrences of the literal string. With `-G`, it looks for added or removed lines matching a regular expression. A line that changes from `legacy_limit=4` to `legacy_limit=5` can match `-G` even though the occurrence count stays the same.

Exercise: try both searches on a sandbox file that adds, edits, and then removes a setting.
