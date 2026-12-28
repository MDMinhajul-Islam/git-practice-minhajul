# List untracked non-ignored paths

Practice note · 2026-12-28 · Synthetic learning example

`git ls-files --others --exclude-standard` lists untracked paths after standard ignore rules are applied.

```sh
git ls-files --others --exclude-standard
```

This is helpful when reviewing what might be accidentally added. Exercise: compare with `git status --short` in a local sandbox. For robust parsing of unusual filenames use the `-z` output format; no tracked files are changed by the command.
