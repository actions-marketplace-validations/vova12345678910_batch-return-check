"""Validate one batch request manifest locally. No network calls."""
import argparse
import json
import sys
from pathlib import Path

def unique_fields(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON field")
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError("nonfinite JSON value")


def records(path):
    with Path(path).open(encoding="utf-8-sig") as file:
        for i, line in enumerate(file, 1):
            try:
                row = json.loads(line, object_pairs_hook=unique_fields, parse_constant=reject_constant)
            except ValueError as exc:
                raise ValueError(f"line {i}: invalid JSON ({exc})") from exc
            if not isinstance(row, dict):
                raise ValueError(f"line {i}: expected a JSON object")
            key = row.get("custom_id")
            if not isinstance(key, str) or not key.strip():
                raise ValueError(f"line {i}: expected a nonempty string custom_id")
            yield i, key, row

def manifest(path):
    requests = {}
    endpoint = model = None
    for i, key, row in records(path):
        if key in requests:
            raise ValueError(f"line {i}: duplicate custom_id {key!r}")
        if row.get("method") != "POST" or not isinstance(row.get("url"), str) or not row["url"].startswith("/v1/") or not isinstance(row.get("body"), dict):
            raise ValueError(f"line {i}: expected POST, a /v1/ endpoint and an object body")
        url = row["url"]
        if len(url) <= 4 or any(c.isspace() or c in "?#" for c in url):
            raise ValueError(f"line {i}: expected a /v1/ endpoint path without query or fragment")
        if endpoint is not None and endpoint != url:
            raise ValueError(f"line {i}: mixed endpoints. Split requests by URL.")
        endpoint = url
        if "model" in row["body"]:
            name = row["body"]["model"]
            if not isinstance(name, str) or not name.strip():
                raise ValueError(f"line {i}: expected a nonempty model string")
            if model is not None and model != name:
                raise ValueError(f"line {i}: mixed models. Split requests by model.")
            model = name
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
    except (ValueError, RecursionError) as exc:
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
