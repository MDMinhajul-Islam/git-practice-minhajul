# Find commits by their message

Practice note · 2026-12-28 · Synthetic learning example

`git log --grep` selects commits whose message matches a pattern. It is different from searching changed file contents.

```sh
git log --oneline --grep='practice note' -i main
```

The -i flag ignores letter case when matching log patterns. Exercise: choose another known word from a commit subject and inspect the results. To locate the introduction or removal of a code string, use an appropriate pickaxe search instead.
