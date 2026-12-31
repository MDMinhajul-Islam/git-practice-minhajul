# Display canonical author names in history

Compare raw and mailmap-aware author presentation:

```sh
git log -5 --format='%an <%ae>'
git log -5 --format='%aN <%aE>'
```

The uppercase N and E placeholders respect mailmap mappings when available; lowercase forms display the original author fields. A display mapping is not a historical rewrite and does not change who authored a commit.

Practice only with synthetic names and addresses in a disposable repository; avoid sharing personal author emails in screenshots or notes.
