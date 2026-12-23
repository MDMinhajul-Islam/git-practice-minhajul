# Inspect the last changes associated with selected lines

```sh
git blame -L 2,5 -- README.md
```

Blame associates lines with commits, not necessarily the original writer or full history. Line numbers refer to the file version under inspection. Use `git log -p -- README.md` to understand surrounding changes.
