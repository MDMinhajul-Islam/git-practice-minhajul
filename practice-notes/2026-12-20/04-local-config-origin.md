# See where a Git configuration value comes from

```sh
git config --show-origin --show-scope --get core.autocrlf
```

The origin names the source; the scope distinguishes repository-local, user-global, and other levels. No output with exit status 1 means that key was not found, not necessarily that Git has no built-in default.

Exercise: read another key without changing your configuration.
