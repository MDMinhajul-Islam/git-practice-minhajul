# Check branch containment

Use `git branch --contains <sha>` to list local branches whose history includes a commit. Add `-a` to include remote-tracking branches; fetch before relying on those references.

Exercise: make a commit on a practice branch, run the check, fast-forward `main`, and run it again. A squash merge can preserve the patch without preserving the exact commit ID.
