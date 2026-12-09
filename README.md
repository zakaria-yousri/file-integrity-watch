# File Integrity Watch

![File Integrity Watch overview](overview.svg)

**Documentation:** [Hash lifecycle, formats, and limitations](docs/README.md) · [Threat model](THREAT_MODEL.md)

**A local file-integrity monitor built with Python's standard library.** It fingerprints regular files in an authorized folder and reports additions, removals, and content changes against a saved SHA-256 baseline.

## What it shows

- Streaming file hashing in fixed-size blocks to avoid loading large files into memory.
- Deterministic JSON manifests and atomic manifest writes.
- Read-only verification with distinct added, removed, and changed lists.
- Symlink skipping and explicit failure on filesystem read errors.

## Requirements

Python 3.10+; no third-party packages.

## Quick start

From this project directory:

```sh
python monitor.py snapshot sample-data --output integrity-baseline.json
python monitor.py verify sample-data integrity-baseline.json
```

Edit `sample-data/readme.txt`, then run the verify command again to see a change report. Verification exits with status `1` when it finds changes, which makes it suitable for scripts. See [sample-report.json](sample-report.json) for the report shape. Use `--output` to keep the manifest outside the monitored folder.

## Scope and limitations

This is a small integrity-monitoring demo, not a tamper-proof evidence system. Protect the baseline separately: an attacker who can edit both files and manifest can replace the hashes. It skips symbolic links, reads regular files only, and reports file paths rather than file contents. Files changing during a scan are not protected by a filesystem snapshot. Read the [threat model](THREAT_MODEL.md) before relying on the output during an investigation.

