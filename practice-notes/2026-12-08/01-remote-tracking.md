# Local versus remote-tracking branches

After fetching, `git branch -vv` shows the upstream branch for each local branch. Run `git rev-list --left-right --count HEAD...origin/main` to compare two histories. Before trusting the result, fetch so the remote-tracking branch is current.

If the result is `2 3`, your current history has two unique commits and the fetched main branch has three unique commits. Neither branch is simply ahead of the other.
