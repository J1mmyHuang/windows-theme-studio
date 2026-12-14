from __future__ import annotations
import json
from pathlib import Path
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[2]
SCHEMA_PATH = ROOT / "schemas" / "theme-pack.schema.json"

def load_manifest(directory: Path) -> dict:
    with (directory / "theme.json").open(encoding="utf-8") as f:
        return json.load(f)

def validate_theme(directory: Path) -> dict:
    errors = []
    try:
        manifest = load_manifest(directory)
    except Exception as exc:
        return {"valid": False, "errors": [f"theme.json: {exc}"]}
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    errors.extend(error.message for error in Draft202012Validator(schema).iter_errors(manifest))
    for item in manifest.get("assets", []):
        path = item.get("path", "")
        target = directory / path
        try:
            target.resolve().relative_to(directory.resolve())
        except ValueError:
            errors.append(f"asset escapes pack: {path}")
            continue
        if target.suffix.lower() in {".exe", ".dll", ".bat", ".cmd", ".ps1", ".scr", ".msi", ".com"}:
            errors.append(f"executable asset is forbidden: {path}")
        if not target.is_file():
            errors.append(f"missing asset: {path}")
    return {"valid": not errors, "errors": sorted(errors)}
