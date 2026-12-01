#!/usr/bin/env python3
# prep_records.py - $0 deterministic layer.
# No network, no API calls, no model calls of any kind.
# Fetching, validation, and prompt preparation happen here so model
# tokens are spent only on judgment calls.
#
# Usage: python prep_records.py <records.json>
# Reads a JSON list of catalog records, validates each record,
# writes one prompt text file per valid record into prompts/,
# writes manifest.json in the current directory, and prints a
# one-line summary. Standard library only.

import json
import sys
from pathlib import Path

REQUIRED_FIELDS = ("record_id", "title", "type")

ENRICHMENT_INSTRUCTIONS = (
    "Enrichment instructions:\n"
    "- Add subjects, a one-sentence description, and audience tags.\n"
    "- Verify every added field against the record text.\n"
    "- If the record text does not support a field, drop it and say why.\n"
    "- Never use a subject that appears only in a different record.\n"
    "- Keep the original title, creator, date, type, and record ID exactly as given, character for character.\n"
)


def has_text(value):
    """Return True when a description/contents value is present and non-empty."""
    if value is None:
        return False
    if isinstance(value, str):
        return bool(value.strip())
    if isinstance(value, (list, dict)):
        return bool(value)
    return bool(value)


def validate_record(record):
    """Return a list of validation errors for one record; empty means valid."""
    if not isinstance(record, dict):
        return ["record is not a JSON object"]
    errors = []
    for field in REQUIRED_FIELDS:
        if field not in record:
            errors.append(f"{field} is missing")
            continue
        value = record[field]
        if value is None:
            errors.append(f"{field} is missing or null")
        elif isinstance(value, str) and not value.strip():
            errors.append(f"{field} is empty")
        elif isinstance(value, (list, dict)) and not value:
            errors.append(f"{field} is empty")
    return errors


def classify_record(record):
    """Return "rich" when a description or contents is present, else "thin"."""
    if not isinstance(record, dict):
        return "thin"
    if has_text(record.get("description")) or has_text(record.get("contents")):
        return "rich"
    return "thin"


def format_record_text(record):
    """Render every field of the record exactly as given, one field per line."""
    lines = []
    for key, value in record.items():
        if value is None:
            rendered = "null"
        elif isinstance(value, str):
            rendered = value
        else:
            rendered = json.dumps(value, ensure_ascii=False)
        lines.append(f"{key}: {rendered}")
    return "\n".join(lines)


def main(argv):
    if len(argv) != 2:
        print(f"Usage: {argv[0]} <records.json>", file=sys.stderr)
        return 2

    records_path = Path(argv[1])
    try:
        with open(records_path, "r", encoding="utf-8") as f:
            records = json.load(f)
    except FileNotFoundError:
        print(f"Error: file not found: {records_path}", file=sys.stderr)
        return 1
    except json.JSONDecodeError as exc:
        print(f"Error: invalid JSON in {records_path}: {exc}", file=sys.stderr)
        return 1
    except OSError as exc:
        print(f"Error: could not read {records_path}: {exc}", file=sys.stderr)
        return 1

    if not isinstance(records, list):
        print(f"Error: {records_path} must contain a JSON list of records", file=sys.stderr)
        return 1

    prompts_dir = Path("prompts")
    prompts_dir.mkdir(parents=True, exist_ok=True)

    manifest = []
    valid_count = 0
    rich_count = 0
    for record in records:
        errors = validate_record(record)
        kind = classify_record(record)
        valid = not errors
        if isinstance(record, dict):
            record_id = record.get("record_id")
        else:
            record_id = None
        if valid:
            valid_count += 1
        if kind == "rich":
            rich_count += 1
        manifest.append({"record_id": record_id, "kind": kind, "valid": valid, "errors": errors})
        if valid:
            safe_id = str(record_id).replace("/", "_").replace("\\", "_")
            prompt_path = prompts_dir / f"{safe_id}.txt"
            prompt_text = format_record_text(record) + "\n\n" + ENRICHMENT_INSTRUCTIONS
            with open(prompt_path, "w", encoding="utf-8") as f:
                f.write(prompt_text)

    total = len(records)
    invalid_count = total - valid_count
    thin_count = total - rich_count

    with open("manifest.json", "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
        f.write("\n")

    print(f"records loaded: {total}, valid: {valid_count}, invalid: {invalid_count}, rich: {rich_count}, thin: {thin_count}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
