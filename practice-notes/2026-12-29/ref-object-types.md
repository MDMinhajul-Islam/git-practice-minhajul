# Inspect objects referenced by local tags

Practice note · 2026-12-29 · Synthetic learning example

The `for-each-ref` format can display a ref's name and the type of object it points to.

```sh
git for-each-ref --format='%(refname:short) %(objecttype)' refs/tags/
```

An annotated tag normally points directly to a tag object, whereas a lightweight tag often points directly to a commit. Exercise: inspect any existing local tags; an empty result is normal in a repository with no tags. This read-only check creates nothing.
