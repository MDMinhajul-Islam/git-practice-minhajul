# Count reachable commits after a known base

```sh
git rev-list --count A..B
```

The A..B range includes commits reachable from B while excluding everything reachable from A. For a linear example A -> C1 -> C2 -> B, the count is three.

On diverged branches it does not count the commits unique to A. To inspect both sides use git rev-list --left-right --count A...B. Always compare verified refs; a count is not a measure of how much code changed.
