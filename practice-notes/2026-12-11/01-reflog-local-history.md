# Look up a previous local HEAD

```sh
git reflog show HEAD --date=iso
git show --stat 'HEAD@{1}'
```

A reflog records local ref movements, not the complete project history or the state of uncommitted files. Fresh clones and other computers have different reflogs, and old entries can expire.

Exercise: switch between existing branches in a disposable checkout, then identify both branch tips in the HEAD reflog. Inspect a SHA with git show rather than resetting anything.
