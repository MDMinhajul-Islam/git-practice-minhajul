# Compare unique patches on two branches

```sh
git log --right-only --cherry-pick --oneline A...B
```

In this read-only command, replace A and B with valid local refs. The symmetric difference selects commits reachable from one ref but not both. --right-only keeps the B side, and --cherry-pick drops commits with equivalent patches on A.

This is a narrower question than comparing final trees: different sequences can still produce the same final content. The option on git log does not cherry-pick anything.
