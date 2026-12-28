# Inspect paths with unresolved merges

Practice note · 2026-12-28 · Synthetic learning example

`git diff --name-only --diff-filter=U` restricts the default diff output to names of unmerged paths.

```sh
git diff --name-only --diff-filter=U
```

If a scratch repository already has a merge conflict, compare this list with its status output before resolving anything. An empty result means no unmerged paths appear in this diff, not necessarily a clean working tree. This command does not resolve or stage conflicts.
