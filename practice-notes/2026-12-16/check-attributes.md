# Inspect attributes applied to a single path

A named attribute can be set, unset, have a value, or be unspecified. This reports attribute rules, not the line endings currently present on disk.

```sh
git check-attr text eol -- notes/example.md
git check-attr --all -- notes/example.md
```

Exercise: Compare a Markdown path and a fixture in a disposable checkout with different .gitattributes rules.
