# Count unique commits on each side of a divergence

The first count belongs to the left revision; the second belongs to the right. Counts describe commit reachability, not whether patches are equivalent.

```sh
git rev-list --left-right --count main...topic
git log --left-right --oneline main...topic
```

Exercise: in a disposable branching example, predict both counts before running the commands.
