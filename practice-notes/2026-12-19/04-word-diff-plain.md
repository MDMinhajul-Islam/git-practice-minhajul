# Review word changes in prose

```sh
git diff --word-diff=plain HEAD~1 HEAD -- practice-notes/
```

Plain word diff marks removed text with `[-...-]` and additions with `{+...+}`. Whitespace usually separates words. Use regular diff if the document itself contains these marker strings.

Exercise: compare both displays after editing one sentence in a disposable repo.
