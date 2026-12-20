# List paths with their change types

```sh
git diff --name-status HEAD~1 HEAD -- practice-notes/
```

Use this to see added, modified, or deleted paths without loading patches. Where rename detection applies, a rename reports both old and new paths.

Exercise: compare with `--name-only` in a disposable repo.
