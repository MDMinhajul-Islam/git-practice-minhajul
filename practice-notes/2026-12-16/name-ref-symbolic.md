# Distinguish a branch checkout from detached HEAD

The first reports a symbolic branch name and returns nonzero for detached HEAD. The second reports the current commit in either case, assuming the checkout has a commit.

```sh
git symbolic-ref --quiet --short HEAD
git rev-parse --short HEAD
```

Exercise: Compare the outputs on a clean sandbox branch and a detached inspection checkout.
