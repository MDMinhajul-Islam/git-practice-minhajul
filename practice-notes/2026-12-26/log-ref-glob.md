# Select history by ref-name patterns

Practice note · 2026-12-26 · Synthetic learning example

Instead of hardcoding many branch names, use `git log --glob` to select refs matching a pattern.

```sh
git log --oneline --glob='refs/heads/experiment-*'
```

Quote the pattern so Git receives it rather than the shell expanding it. Exercise: first inspect the local branch names with `git for-each-ref refs/heads/`, then choose a pattern that matches existing scratch branches. This filters starting refs, not file paths or commit messages, and writes nothing.
