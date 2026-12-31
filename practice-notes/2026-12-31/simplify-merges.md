# Inspect simplified path history

A path-filtered history can contain merges whose relevance is not obvious. Compare these read-only views in a practice repository:

```sh
git log --graph --oneline --full-history -- docs/
git log --graph --oneline --full-history --simplify-merges -- docs/
```

The second view simplifies parent relationships and removes some merges that are redundant for the selected history. Commit graph presentation can change, but the actual repository is unchanged. Use the first view when investigating omitted ancestry.
