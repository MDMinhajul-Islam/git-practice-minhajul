# Find branches at one exact object

Practice note · 2026-12-29 · Synthetic learning example

`git branch --points-at HEAD` lists local branches whose ref points at the current commit.

```sh
git branch --points-at HEAD
```

Exercise: compare it with `git branch --contains HEAD`. A branch that is ahead of HEAD can contain it while pointing at a different commit. The exact-pointing query does not create or modify any branch.
