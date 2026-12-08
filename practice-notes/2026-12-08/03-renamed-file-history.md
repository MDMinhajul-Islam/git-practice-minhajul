# Find history across a rename

In a scratch repo, commit `draft.txt`, rename it to `notes.txt` with `git mv`, and commit again. Use `git log --follow -- notes.txt` to look back through that rename.

Rename detection is heuristic. If a file was also heavily rewritten, inspect the surrounding commit with `git show --stat <sha>` rather than assuming Git will connect the files.
