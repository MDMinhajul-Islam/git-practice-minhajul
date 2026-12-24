# Check whether a path is tracked

```sh
git ls-files --error-unmatch -- README.md
```

An indexed matching path is printed; an unmatched path produces an error and nonzero exit. This checks the index, so a tracked file deleted from the working tree can still match. Use a path known to your practice repo.
