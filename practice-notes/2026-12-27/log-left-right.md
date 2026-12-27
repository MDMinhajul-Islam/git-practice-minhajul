# Compare divergent history by reachability

Practice note · 2026-12-27 · Synthetic learning example

For two branch refs, a three-dot log with --left-right shows commits reachable from only one of the tips.

```sh
git log --left-right --oneline main...scratch
```

The left marker identifies commits unique to main; the right marker identifies those unique to scratch. Exercise: compare it with `git log main..scratch`, which selects the right-side history only. This describes commit ancestry, not whether patches are equivalent.
