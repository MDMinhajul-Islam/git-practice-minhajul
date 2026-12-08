# Choose the right Git diff range

`git diff main feature` compares the two endpoint trees. `git diff main...feature` compares the shared base against the feature branch tip, which usually answers “what does this feature introduce?”

Exercise: in a practice clone, make different file changes on each branch, then compare the two commands. Add `--stat` for a quick overview.
