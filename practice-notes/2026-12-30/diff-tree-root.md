# Inspect a root commit as additions

```sh
git diff-tree --root --no-commit-id --name-status -r <commit>
```

Replace the placeholder with a commit SHA in the sandbox. A root commit has no parent. The --root option lets Git compare it against an empty tree; without that option a root may show no changes. The recursive flag walks nested paths.

Expected output for a synthetic root containing README.md is an A status for README.md. This command inspects objects and leaves both the index and working tree untouched.
