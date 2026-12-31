# Inspect local object-store usage

Run `git count-objects -vH` to explore the local repository object store. Useful fields include loose object count, pack-file count, packed object count, and size-pack.

Compare the output in two disposable repositories of different sizes. The output describes local object storage, not the sum of tracked file sizes or necessarily the size of remote storage.

This command is read-only; no garbage collection or pruning is needed for the exercise.
