# Use a Git pathspec instead of shell expansion

Quoting prevents the shell from expanding the pattern against the current filesystem. The glob magic lets Git interpret the pathspec against its tracked paths.

```sh
git ls-files -- ':(glob)notes/**/*.md'
```

Exercise: create one tracked Markdown file and one untracked Markdown file under notes in a sandbox, and predict which is listed.
