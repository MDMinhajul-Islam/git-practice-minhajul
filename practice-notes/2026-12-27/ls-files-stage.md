# Inspect the index stages

Practice note · 2026-12-27 · Synthetic learning example

`git ls-files --stage` reports mode, object ID, stage number and path for tracked index entries.

```sh
git ls-files --stage -- practice.md
```

Ordinary resolved paths use stage 0. During an unresolved merge Git can store stage 1 (base), 2 (ours) and 3 (theirs); not every conflict has all three entries. Exercise: inspect a normal tracked scratch file and locate its stage number. Do not create a conflict just to run the command.
