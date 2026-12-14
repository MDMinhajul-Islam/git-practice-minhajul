# Check where an effective Git setting comes from

Local and global configuration can specify the same key. Showing scope and origin alongside all values reveals where the settings were read. These commands don't change configuration.

```sh
git config --show-scope --show-origin --get-all core.autocrlf
```

Exercise: if this key is unset, repeat with a non-sensitive key you know is configured.
