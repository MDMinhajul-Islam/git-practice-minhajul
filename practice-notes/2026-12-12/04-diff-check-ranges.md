# Check a committed branch patch for whitespace errors

```sh
git diff --check main...topic
```

Unlike a staged whitespace check, this examines the patch from the merge base to the tip of topic, so it includes changes already committed there. It reports whitespace errors and conflict markers introduced by the patch and exits nonzero when found. It does not replace a formatter or validate untouched files.

Exercise: in a disposable checkout, commit a note with trailing spaces on a topic branch and trace the reported path and line.
