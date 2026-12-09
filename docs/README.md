# File Integrity Watch documentation

File Integrity Watch is a dependency-free Python CLI with `snapshot` and `verify` commands. It hashes regular files in a selected local folder and compares them with a saved SHA-256 manifest.

## Quick start

```sh
python monitor.py snapshot sample-data --output integrity-baseline.json
python monitor.py verify sample-data integrity-baseline.json
```

Requires Python 3.10+. Keep the manifest outside the folder being monitored. Edit [sample data](../sample-data/readme.txt) and run verify again to see a change report. Exit code 1 means changes were detected.

## Hash lifecycle

### Snapshot

1. Walk the requested directory without following symbolic links.
2. Hash regular files in fixed-size chunks using SHA-256.
3. Sort relative paths and write a versioned JSON manifest through a temporary file and replace operation.

### Verify

1. Validate manifest version, algorithm, and digest shape.
2. Recompute hashes with the same traversal rules.
3. Compare path sets and digests, then report added, removed, and changed paths.

## Formats and interpretation

The manifest records a format version, algorithm, and mapping from relative path to lowercase hexadecimal digest. The report shows `clean` or `changes_detected`, files checked, and the three path lists. See the [sample report](../sample-report.json). A changed digest indicates the bytes differ from the baseline; it does not establish who changed the file or why.

## Scope and limitations

Verification does not modify the monitored directory and reports paths rather than file contents. The tool skips symbolic links. It cannot protect a manifest that an attacker can edit alongside the monitored files, and files changing during a scan are not protected by a filesystem snapshot. Store baselines separately and protect them with appropriate controls. See the [threat model](../THREAT_MODEL.md).
