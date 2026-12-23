# Exclude a subdirectory during a review

```sh
git diff --name-only HEAD~1 HEAD -- 'practice-notes/**' ':(exclude)practice-notes/archive/**'
```

Positive pathspecs select candidates, then exclude pathspecs remove matches. Keep shell quoting so Git rather than the shell interprets the patterns. Run in a disposable repo first.
