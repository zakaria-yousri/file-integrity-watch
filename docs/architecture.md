# Architecture and hash lifecycle

File Integrity Watch is a standard-library Python CLI with `snapshot` and `verify` subcommands.

## Snapshot

1. Resolve the selected directory and walk it without following symlinks.
2. Read regular files in fixed-size chunks and calculate SHA-256 digests.
3. Sort relative paths and write a versioned JSON manifest via a temporary file and replace operation.

## Verify

1. Validate the manifest version, algorithm, and digest shape.
2. Recalculate current hashes using the same traversal rules.
3. Compare path sets and digest values to report added, removed, and changed files.

Verification does not modify the monitored directory. It returns exit code `1` when changes are present, which is useful for a calling script. It cannot protect a baseline that an attacker can edit alongside the monitored files.
