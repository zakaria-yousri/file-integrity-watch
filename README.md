# File Integrity Watch 🧾

**A local SHA-256 integrity monitor that compares a folder with a saved baseline and reports added, removed, or changed files.**

![File Integrity Watch overview](overview.svg)

[Overview](#overview) · [Hash lifecycle](#hash-lifecycle) · [Project structure](#project-structure) · [Run the demo](#run-the-demo) · [Sample result](#sample-result) · [Safety and limits](#safety-and-limits)

---

## Overview

File Integrity Watch provides two commands: `snapshot` creates a versioned manifest of regular files, and `verify` compares a later scan to that manifest. It uses Python’s standard library and operates on a folder selected by the user.

The project demonstrates a basic integrity-checking workflow. A local manifest is not tamper-proof evidence: someone who can change both the monitored files and the baseline can replace the recorded hashes.

### What this project demonstrates

- Streaming file reads in fixed-size blocks for SHA-256 hashing.
- Deterministic manifests based on sorted relative paths.
- Atomic manifest output through a temporary file and replace operation.
- Clear reporting for added, removed, and changed files.
- Symlink skipping and explicit handling of read errors.

## Hash lifecycle

```mermaid
flowchart LR
  A[Authorized local folder] --> B[Walk regular files]
  B --> C[Stream SHA-256]
  C --> D[Versioned baseline manifest]
  D --> E[Later verification scan]
  E --> F[Added / Removed / Changed]
  F --> G[Human review]
```

## Project structure

| Path | Purpose |
| --- | --- |
| `monitor.py` | Snapshot and verify CLI commands |
| `sample-data/` | Small fictional folder for the walkthrough |
| `sample-report.json` | Example change report |
| `overview.svg` | Project overview graphic |
| `docs/` | Architecture, manifest format, and limitations |
| `THREAT_MODEL.md` | Scope, assumptions, and safe-use notes |

## Run the demo

Requires **Python 3.10 or newer**. There are no third-party dependencies.

```bash
python monitor.py snapshot sample-data --output integrity-baseline.json
python monitor.py verify sample-data integrity-baseline.json
```

To see a change, edit `sample-data/readme.txt` and run the verify command again. Verification exits with status `1` when it detects changes, which can be useful to a calling script. Store the baseline outside the monitored folder.

## Sample result

The included fictional report shows `readme.txt` changed relative to the baseline.

```text
$ python monitor.py snapshot sample-data --output integrity-baseline.json
status: baseline_created  files_recorded: 1
$ python monitor.py verify sample-data integrity-baseline.json
status: changes_detected  changed: ["readme.txt"]  added: []  removed: []
exit status: 1
```

### Investigation walkthrough

- **Observation:** verification reports that the relative path `readme.txt` differs from the recorded baseline.
- **Evidence:** the manifest stores its SHA-256 digest; the verification report lists the path under `changed`. The same sequence can be reproduced by editing the sample file between snapshot and verify.
- **Inference:** the file bytes changed after the baseline was made, so the file and baseline provenance should be checked.
- **Limit:** this cannot identify who changed the file or why. A person able to replace both the file and manifest can defeat a local comparison; keep trusted baselines separately.

![Illustrative integrity verification report](docs/report-preview.svg)

See the [sample report](sample-report.json) and the [manifest and report format guide](docs/data-format.md).

## Documentation

- [Documentation index](docs/README.md)
- [Architecture and hash lifecycle](docs/architecture.md)
- [Manifest and report formats](docs/data-format.md)
- [Threat model](THREAT_MODEL.md)

## Safety and limits

Select only folders you are authorized to inspect. The program reads regular files in that folder, skips symlinks, and does not upload file contents. Verification does not modify the monitored folder. Protect the baseline separately; this tool cannot defend against an attacker who can replace both the files and manifest. Files changing during a scan are not protected by a filesystem snapshot.

## License

[MIT](LICENSE)
