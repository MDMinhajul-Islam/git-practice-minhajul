# Git's executable-bit changes

Run `git diff --summary` to spot mode-only changes. Git commonly records regular files as `100644` and executable files as `100755`; it does not track every Unix permission bit.

In a scratch repo, try `git update-index --chmod=+x script.sh` on an already tracked file, then use `git diff --cached --summary` to confirm the staged result.
