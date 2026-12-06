# Keep generated files out of Git

A shared Python project can usually ignore `__pycache__/` and `.venv/`. Never commit credentials. For a local-only ignore rule in your clone, use `.git/info/exclude` instead of committing a rule for everyone.

Try `git check-ignore -v -- .venv/example.txt` to see which rule matches. Ignore rules do not remove files that are already tracked.
