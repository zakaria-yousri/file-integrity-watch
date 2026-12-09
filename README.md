# File Integrity Watch

![File Integrity Watch overview](overview.svg)

A standard-library Python CLI that fingerprints files in an authorized local folder and reports added, removed, or changed files against a saved SHA-256 baseline. It does not modify the monitored folder and makes no network requests.

## Requirements

Python 3.10+; no third-party packages.

## Quick start

From this project directory:

```sh
python monitor.py snapshot sample-data --output integrity-baseline.json
python monitor.py verify sample-data integrity-baseline.json
```

Edit `sample-data/readme.txt`, then run the verify command again to see a change report. Verification exits with status `1` when it finds changes, which makes it suitable for scripts. Use `--output` to keep the manifest outside the monitored folder.

## Scope and limitations

This is a small integrity-monitoring demo, not a tamper-proof evidence system. Protect the baseline separately: an attacker who can edit both files and manifest can replace the hashes. It skips symbolic links, reads regular files only, and reports file paths rather than file contents.
