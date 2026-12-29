# Inspect stored and working-tree line endings

Practice note · 2026-12-29 · Synthetic learning example

`git ls-files --eol` shows line-ending information for tracked index and working-tree files, alongside their applicable end-of-line attributes.

```sh
git ls-files --eol -- practice.md
```

Exercise: inspect an existing text file and distinguish the i/ (index) and w/ (working tree) fields. This helps diagnose CRLF versus LF differences without converting any file.
