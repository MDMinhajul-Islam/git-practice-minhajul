# Check whether one ref is an ancestor of another

```sh
git merge-base --is-ancestor A B
echo $?
```

Replace A and B with known valid commits in a practice repository. Exit code 0 means A is reachable by walking parents of B; 1 means it is not. Other errors must not be interpreted as a negative result.

Example graph: A -> B -> C. A is an ancestor of C, but C is not an ancestor of A. This check is useful before reasoning about fast-forward safety. It does not perform a merge or change a ref.
