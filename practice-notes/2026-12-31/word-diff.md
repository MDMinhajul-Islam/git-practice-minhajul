# Review word-level changes

Use `git diff --word-diff=plain -- notes.md` to inspect modified words rather than only complete lines. This is useful for proofreading prose or documentation.

In plain mode, removed text is marked `[-old-]` and added text is marked `{+new+}`. These markers are display notation, not file contents; if the input already contains such markers, the output may be ambiguous.

Exercise: in a disposable practice repository, change a single word in a paragraph and compare normal diff with word-diff. Neither command edits the working tree.
