# Compare branch changes without depending on commit IDs

```sh
git cherry -v main topic
```

A plus marks a topic commit for which Git did not find an equivalent patch upstream; a minus marks one with an equivalent patch. This is useful after rebasing or cherry-picking a change, since commit hashes can differ. Patch equivalence is not proof that two branch tips have the same whole-tree state.

Exercise: in a disposable checkout, compare a branch containing one already-applied patch plus one new patch.
