#!/usr/bin/env python3
"""Validate RTNO contract fixtures against JSON Schema."""

from __future__ import annotations

import json
import sys
from pathlib import Path

try:
    from jsonschema import Draft202012Validator
    from jsonschema.exceptions import ValidationError
except ImportError:
    print("Install jsonschema: pip install jsonschema", file=sys.stderr)
    sys.exit(1)

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schemas/v1/packet-window-event.schema.json"
FIXTURES_DIR = ROOT / "fixtures/v1/packet-window-event"


def load_json(path: Path) -> object:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def main() -> int:
    schema = load_json(SCHEMA_PATH)
    validator = Draft202012Validator(schema)

    failures: list[str] = []

    for path in sorted((FIXTURES_DIR / "valid").glob("*.json")):
        try:
            validator.validate(load_json(path))
        except ValidationError as exc:
            failures.append(f"valid fixture failed: {path.name}: {exc.message}")

    for path in sorted((FIXTURES_DIR / "invalid").glob("*.json")):
        try:
            validator.validate(load_json(path))
            failures.append(f"invalid fixture passed unexpectedly: {path.name}")
        except ValidationError:
            pass

    if failures:
        for message in failures:
            print(message, file=sys.stderr)
        return 1

    valid_count = len(list((FIXTURES_DIR / "valid").glob("*.json")))
    invalid_count = len(list((FIXTURES_DIR / "invalid").glob("*.json")))
    print(f"Validated {valid_count} valid and {invalid_count} invalid fixtures.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
