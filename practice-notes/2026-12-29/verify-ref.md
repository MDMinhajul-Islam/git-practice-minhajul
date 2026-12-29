# Validate an expected commit reference

Practice note · 2026-12-29 · Synthetic learning example

`git rev-parse --verify` resolves a single revision or reports failure. Adding the type suffix `^{commit}` requires the result to resolve to a commit.

```sh
git rev-parse --verify 'HEAD^{commit}'
```

Exercise: try a nonexistent scratch ref and observe the nonzero status. Do not substitute an unresolved name with a guessed commit. This command reads metadata and changes no ref.
