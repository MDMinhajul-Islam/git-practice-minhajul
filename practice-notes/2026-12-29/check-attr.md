# Identify how Git attributes apply to a path

Practice note · 2026-12-29 · Synthetic learning example

`git check-attr` reports which configured attributes apply to a specified path. This is separate from ignore rules.

```sh
git check-attr text eol -- practice.md
```

Exercise: compare the result for an existing Markdown file and a binary file in a scratch repository. An unspecified attribute means no effective rule for that attribute was reported for the path. Do not change attributes solely to make this output look uniform.
