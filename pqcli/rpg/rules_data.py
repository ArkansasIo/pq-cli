"""Versioned JSON rules catalogue loading and validation."""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any

RULES_SCHEMA_VERSION = 1
DEFAULT_RULES_DIR = Path(__file__).resolve().parents[2] / "rules"
REQUIRED_ROOT_FIELDS = {"schema_version", "catalog_id", "source", "records"}


def validate_rules_payload(payload: Any, *, expected_id: str | None = None) -> dict[str, Any]:
    if not isinstance(payload, dict):
        raise ValueError("rules catalogue root must be an object")
    missing = REQUIRED_ROOT_FIELDS - payload.keys()
    if missing:
        raise ValueError(f"rules catalogue missing fields: {', '.join(sorted(missing))}")
    if payload["schema_version"] != RULES_SCHEMA_VERSION:
        raise ValueError("unsupported rules catalogue schema version")
    catalog_id = payload["catalog_id"]
    if not isinstance(catalog_id, str) or not catalog_id.strip():
        raise ValueError("catalog_id must be a non-empty string")
    if expected_id is not None and catalog_id != expected_id:
        raise ValueError("catalogue id does not match requested id")
    source = payload["source"]
    if not isinstance(source, dict) or not source.get("license"):
        raise ValueError("rules source must declare a license")
    records = payload["records"]
    if not isinstance(records, list):
        raise ValueError("rules records must be an array")
    seen: set[str] = set()
    for record in records:
        if not isinstance(record, dict):
            raise ValueError("rules records must contain objects")
        record_id = record.get("id")
        if not isinstance(record_id, str) or not record_id.strip():
            raise ValueError("every rules record requires a stable id")
        if record_id in seen:
            raise ValueError(f"duplicate rules record id: {record_id}")
        seen.add(record_id)
    return payload


def load_rules_catalog(catalog_id: str, rules_dir: Path = DEFAULT_RULES_DIR) -> dict[str, Any]:
    if not catalog_id or Path(catalog_id).name != catalog_id:
        raise ValueError("catalogue id must be a simple filename stem")
    path = rules_dir / f"{catalog_id}.json"
    with path.open("r", encoding="utf-8") as handle:
        return validate_rules_payload(json.load(handle), expected_id=catalog_id)


def load_all_rules(rules_dir: Path = DEFAULT_RULES_DIR) -> dict[str, dict[str, Any]]:
    paths = sorted(path for path in rules_dir.glob("*.json") if path.name != "schema.json")
    if not paths:
        raise FileNotFoundError(f"no rules catalogues found in {rules_dir}")
    return {path.stem: load_rules_catalog(path.stem, rules_dir) for path in paths}
