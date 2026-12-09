# Manifest and report formats

## Baseline manifest

Snapshot mode writes a versioned JSON object with `format_version`, `algorithm`, and a `files` mapping from relative path to lowercase hexadecimal SHA-256 digest.

```json
{
  "format_version": 1,
  "algorithm": "sha256",
  "files": {
    "readme.txt": "<64 hexadecimal characters>"
  }
}
```

Do not edit placeholder values literally. Create a real manifest with the `snapshot` command and store it separately from the monitored folder.

## Verification report

The report has a `status` (`clean` or `changes_detected`), `files_checked`, and path lists for `added`, `removed`, and `changed`. [sample-report.json](../sample-report.json) shows a fictional changed-file report.
