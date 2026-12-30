# Distinguish moved lines in a patch

```sh
git diff --color=always --color-moved=zebra A B
```

Replace A and B with sandbox refs. The zebra rendering highlights blocks of added lines that match deleted lines elsewhere in the patch. It can help reviewers recognize reordering instead of wholly new code.

Movement highlighting is a display aid, not proof of semantic equivalence; inspect context and tests. Explicit color escape sequences are for terminal review rather than machine-readable output.
