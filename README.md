# File Integrity Watch

![Overview of the file check](overview.svg)

This tool saves file hashes in a baseline. Later, it compares the folder with that baseline and lists files that were added, changed, or removed.

## Run

Requires Python 3.10 or newer. No extra packages are needed.

~~~powershell
python monitor.py snapshot sample-data --output integrity-baseline.json
python monitor.py verify sample-data integrity-baseline.json
~~~

To see a change, edit sample-data/readme.txt and run the verify command again.

## Example

The sample report shows readme.txt as changed.

![Sample verification report](docs/report-preview.svg)

## How it works

The tool uses SHA-256 for each regular file. The baseline is a normal JSON file. Keep it outside the folder being checked. Anyone who can edit both the files and the baseline can replace the recorded hashes.

More details: [data format](docs/data-format.md), [design](docs/architecture.md), [threat model](THREAT_MODEL.md).

## License

MIT.