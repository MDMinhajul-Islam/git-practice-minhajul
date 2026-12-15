# Read staged file contents without changing the checkout

The colon-path expression reads the index's normal stage, while the two diffs compare HEAD to index and index to worktree, respectively. Run from the repository root.

```sh
git show :notes/example.md
git diff --cached -- notes/example.md
git diff -- notes/example.md
```

Exercise: Stage an edit in a sandbox, make a second unstaged edit, and determine which version each command shows.
