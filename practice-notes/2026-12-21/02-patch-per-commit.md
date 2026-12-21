# Read how a path changed in each commit

```sh
git log -p -3 -- practice-notes/
```

This prints patches for up to three commits selected by the path-limited log. Use it for a narrative of changes rather than the cumulative difference between two endpoints.
