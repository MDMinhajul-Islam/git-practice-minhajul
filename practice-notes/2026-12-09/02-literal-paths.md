# Separating Git revisions from paths

Use `git diff main -- src/main.py` to compare a path against `main`. Everything after `--` is interpreted as a path specification, so a branch and file with the same name no longer make the command ambiguous.

In a practice repo, try `git log -- main` when `main` is also a filename. Contrast it with `git log main --`.
