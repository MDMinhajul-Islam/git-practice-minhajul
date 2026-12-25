# Join nearby patch hunks with optional context

```sh
git diff --inter-hunk-context=3 HEAD~1 HEAD -- practice-notes/
```

Nearby hunks can be fused when the unchanged gap is short enough. This affects patch presentation, not the stored commit or changed lines. Compare with a default diff of a disposable edit.
