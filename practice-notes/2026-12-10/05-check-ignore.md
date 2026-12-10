# Find the source of an ignore match

```sh
git check-ignore -v -- scratch/report.tmp
git status --short --ignored -- scratch/report.tmp
```

The verbose check reports the source, line number, and matching pattern when a path matches. A file already tracked by Git is not checked by default; to inspect the rule that would apply without the index, use `git check-ignore -v --no-index -- path`. This does not untrack a file.

Exercise: in a disposable checkout, compare a rule in a local exclude file with an exception in a nested .gitignore. Check the pattern and the actual status rather than relying on the pattern alone.
