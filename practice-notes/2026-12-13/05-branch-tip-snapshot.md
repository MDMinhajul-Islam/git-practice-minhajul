# Check tree equality without comparing commit IDs

Two different commits can point to the same tree. Resolve each branch tip to its tree ID to check snapshot equality; this does not tell you whether the branch histories are equivalent.

```sh
git rev-parse 'main^{tree}'
git rev-parse 'topic^{tree}'
git diff --stat main topic
```

Exercise: find two local tips that differ in history but have identical content, then verify their tree IDs match.
