#!/usr/bin/env python3
"""Create and verify SHA-256 baselines for files in an authorized local folder."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import tempfile
from pathlib import Path

FORMAT_VERSION = 1
CHUNK_SIZE = 1024 * 1024


def raise_walk_error(error: OSError) -> None:
    raise error


def digest_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(CHUNK_SIZE), b""):
            digest.update(chunk)
    return digest.hexdigest()


def collect(root: Path) -> dict[str, str]:
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError(f"not a directory: {root}")
    records: dict[str, str] = {}
    for current, dirs, files in os.walk(
        root, followlinks=False, onerror=raise_walk_error
    ):
        current_path = Path(current)
        dirs[:] = sorted(d for d in dirs if not (current_path / d).is_symlink())
        for name in sorted(files):
            path = current_path / name
            if path.is_symlink() or not path.is_file():
                continue
            rel = path.relative_to(root).as_posix()
            records[rel] = digest_file(path)
    return records


def build_report(root: Path, baseline_path: Path) -> dict:
    baseline = json.loads(baseline_path.read_text(encoding="utf-8"))
    if not isinstance(baseline, dict):
        raise ValueError("baseline must contain a JSON object")
    if baseline.get("format_version") != FORMAT_VERSION or not isinstance(
        baseline.get("files"), dict
    ):
        raise ValueError("unsupported or malformed baseline file")
    if baseline.get("algorithm") != "sha256":
        raise ValueError("baseline algorithm must be sha256")
    current = collect(root)
    expected = baseline["files"]
    for relative_path, digest in expected.items():
        if (
            not isinstance(relative_path, str)
            or not isinstance(digest, str)
            or len(digest) != 64
        ):
            raise ValueError("baseline contains an invalid path or SHA-256 digest")
        try:
            int(digest, 16)
        except ValueError as exc:
            raise ValueError(
                "baseline contains a non-hexadecimal SHA-256 digest"
            ) from exc
    added = sorted(current.keys() - expected.keys())
    removed = sorted(expected.keys() - current.keys())
    changed = sorted(
        name
        for name in current.keys() & expected.keys()
        if current[name] != expected[name]
    )
    return {
        "root": str(root.resolve()),
        "files_checked": len(current),
        "status": "clean" if not (added or removed or changed) else "changes_detected",
        "added": added,
        "removed": removed,
        "changed": changed,
    }


def write_json(path: Path, value: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(
        prefix=f".{path.name}.", suffix=".tmp", dir=path.parent
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
            json.dump(value, stream, indent=2, sort_keys=True)
            stream.write("\n")
        Path(temp_name).replace(path)
    except Exception:
        Path(temp_name).unlink(missing_ok=True)
        raise


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    snapshot = commands.add_parser("snapshot", help="write a SHA-256 baseline")
    snapshot.add_argument("folder", type=Path)
    snapshot.add_argument(
        "--output", type=Path, default=Path("integrity-baseline.json")
    )
    verify = commands.add_parser(
        "verify", help="compare a folder with an existing baseline"
    )
    verify.add_argument("folder", type=Path)
    verify.add_argument("baseline", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "snapshot":
            files = collect(args.folder)
            result = {
                "format_version": FORMAT_VERSION,
                "algorithm": "sha256",
                "files": files,
            }
            write_json(args.output, result)
            print(
                json.dumps(
                    {
                        "status": "baseline_created",
                        "files_recorded": len(files),
                        "output": str(args.output),
                    },
                    indent=2,
                )
            )
        else:
            report = build_report(args.folder, args.baseline)
            print(json.dumps(report, indent=2))
            if report["status"] != "clean":
                return 1
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        parser.error(str(exc))
    return 0


if __name__ == "__main__":
    sys.exit(main())
