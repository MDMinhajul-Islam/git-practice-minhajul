# Summarize authors in an explicit range

```sh
git shortlog -sne main~5..main
```

Use a branch with at least five first-parent hops. The range includes commits reachable from `main` but not from `main~5`, so it can contain more than five commits if merges brought in side history. The flags show counts, sort by count, and include email addresses.

For exactly the latest five first-parent entries instead, inspect `git log --first-parent -5 --format='%h %an %s' main`. Only share team author emails where appropriate.
