# Find text changes that match a pattern

```sh
git log -G '^[+-]?[[:space:]]*TODO' --oneline -- practice-notes/
```

`-G` matches added or removed lines whose text matches the regular expression. It differs from `-S`, which tracks occurrence counts. The leading optional signs in this example are literal text pattern characters, not patch metadata.
