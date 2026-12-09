# Threat model

## Goal

Detect file additions, removals, and content changes in a local folder by comparing its SHA-256 digests with an operator-created baseline.

## Protected assets and boundaries

- Input: a folder and a JSON baseline explicitly selected by the operator.
- Output: relative file paths and change categories; file contents are never included in the report.
- Network and write boundary: verification makes no network requests and does not modify the monitored folder. Snapshot mode writes only the output manifest.
- Symbolic links are skipped so the scan does not follow them outside the selected folder.

## In scope

- Accidental or unexpected file content changes between snapshots.
- Added and removed regular files.
- Malformed or unsupported manifest data and filesystem read errors.

## Out of scope and limitations

- A tamper-proof audit trail. An actor who can alter both the files and the baseline can replace the expected digests.
- Malware attribution, process monitoring, real-time alerts, secure boot, or forensic chain of custody.
- Files that change while the scan is reading them; this tool is not a filesystem snapshot mechanism.

## Safe operation

Store the baseline somewhere protected and separate from the monitored data. Use it only on folders you are authorized to inspect. Read the [usage notes](README.md#scope-and-limitations) before using it for incident response.
