# Inspect structured commit footers

```sh
git log -5 --format='%h %(trailers:key=Reviewed-by,valueonly)'
```

This reads `Reviewed-by` values from Git's parsed commit trailers. A blank value means no matching parsed trailer; it is not evidence that no review happened.

Exercise: in a disposable repo, make a commit with a blank line before a `Reviewed-by: Example Reviewer` footer and run the command again.
