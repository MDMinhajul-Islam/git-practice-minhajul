# Inspect an object type without printing its body

Use `git cat-file -t HEAD` to inspect the type of the object named by HEAD, and `git cat-file -t HEAD^{tree}` to inspect the associated tree type.

Expected output is commit for the first example and tree for the second in a normal nonempty repository. A tracked file at a known revision, referenced by `HEAD:path/to/file`, generally resolves to a blob.

This is useful when learning that commit, tree and blob objects are distinct; all three examples only read object metadata.
