# Inspect multiple Git object headers

Practice note · 2026-12-26 · Synthetic learning example

`git cat-file --batch-check` reads object names from standard input and prints information about each resolved object without showing its full content.

```sh
printf '%s\n' HEAD 'HEAD^{tree}' | git cat-file --batch-check
```

The two entries refer to the current commit and its tree. The default response includes object ID, type and size in bytes. Exercise: add a nonexistent ref and observe its reported missing status. The object size is not necessarily its compressed disk usage.
