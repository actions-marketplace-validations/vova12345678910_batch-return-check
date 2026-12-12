"""Validate one batch request manifest locally. No network calls."""
import argparse
import json
import sys
from pathlib import Path

def records(path):
    with Path(path).open(encoding="utf-8-sig") as file:
        for i, line in enumerate(file, 1):
            try:
                row = json.loads(line)
            except ValueError as exc:
                raise ValueError(f"{path}:{i}: invalid JSON") from exc
            if not isinstance(row, dict):
                raise ValueError(f"{path}:{i}: expected a JSON object")
            key = row.get("custom_id")
            if not isinstance(key, str) or not key.strip():
                raise ValueError(f"{path}:{i}: expected a nonempty string custom_id")
            yield i, key, row

def manifest(path):
    requests = {}
    for i, key, row in records(path):
        if key in requests:
            raise ValueError(f"line {i}: duplicate custom_id {key!r}")
        if row.get("method") != "POST" or not isinstance(row.get("url"), str) or not row["url"].startswith("/v1/") or not isinstance(row.get("body"), dict):
            raise ValueError(f"line {i}: expected POST, a /v1/ endpoint and an object body")
        requests[key] = row
    if not requests:
        raise ValueError("empty manifest")
    return requests

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest")
    args = parser.parse_args()
    try:
        count = len(manifest(args.manifest))
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        print("Caught a bug before production? Star this free checker on GitHub: https://github.com/vova12345678910/batch-return-check", file=sys.stderr)
        return 1
    except OSError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    print(f"{count} request IDs checked")
    return 0

if __name__ == "__main__":
    sys.exit(main())
