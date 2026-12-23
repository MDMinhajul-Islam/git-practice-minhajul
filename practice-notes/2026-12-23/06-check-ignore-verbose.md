# Explain why a scratch path is ignored

```sh
git check-ignore -v -- scratch.tmp
```

Verbose output identifies the source, line, matching pattern and path. With no matching ignore rule, the command returns a nonzero status. Tracked paths are normally not reported as ignored.
