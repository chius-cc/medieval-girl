#!/usr/bin/env python3
"""Validate the medieval-girl repository data.

Stdlib-only by default. If jsonschema is installed, character.json is also
validated against schema/character.schema.json.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEX = re.compile(r"^#[0-9A-Fa-f]{6}$")
ASSET_STATUSES = {"planned", "ready", "deprecated"}

def load_json(rel):
    with (ROOT / rel).open(encoding="utf-8") as f:
        return json.load(f)

def main() -> int:
    errors = []
    character = load_json("character.json")
    palette = load_json("palette.json")
    card = load_json("card/card.json")
    load_json("schema/character.schema.json")

    for key in ["schema_version", "id", "version", "status", "identity", "provenance", "appearance", "assets", "rights"]:
        if key not in character:
            errors.append(f"character.json missing {key}")
    if character.get("status") != "unofficial-fan-made":
        errors.append("character.json status must be unofficial-fan-made")
    if character.get("canonical_name") is not None:
        errors.append("canonical_name must stay null until an official name is sourced")
    rights = character.get("rights", {})
    if rights.get("unofficial") is not True:
        errors.append("rights.unofficial must be true")
    if rights.get("source_media_included") is not False:
        errors.append("rights.source_media_included must be false")
    if rights.get("character_design_license_granted") is not False:
        errors.append("rights.character_design_license_granted must be false")

    for color in palette.get("colors", []):
        if not HEX.match(color.get("hex", "")):
            errors.append(f"palette color {color.get('name')} has invalid hex {color.get('hex')}")
    if len(palette.get("colors", [])) < 8:
        errors.append("palette should contain at least 8 colors")

    for asset in character.get("assets", []):
        if asset.get("status") not in ASSET_STATUSES:
            errors.append(f"asset {asset.get('id')} has invalid status {asset.get('status')}")
        if asset.get("status") == "ready" and not (ROOT / asset.get("path", "")).exists():
            errors.append(f"ready asset missing file: {asset.get('path')}")

    if card.get("spec") != "chara_card_v3" or card.get("spec_version") != "3.0":
        errors.append("card/card.json must be Character Card V3 spec_version 3.0")
    if not card.get("data", {}).get("source"):
        errors.append("card/card.json must list source URLs")

    try:
        from jsonschema import Draft202012Validator
    except ImportError:
        print("[info] jsonschema not installed; skipped JSON Schema validation")
    else:
        schema = load_json("schema/character.schema.json")
        for err in sorted(Draft202012Validator(schema).iter_errors(character), key=lambda e: list(e.path)):
            errors.append(f"schema: {'.'.join(map(str, err.path)) or '<root>'}: {err.message}")

    if errors:
        for err in errors:
            print(f"[FAIL] {err}")
        return 1
    print(f"[OK] character v{character.get('version')} palette={len(palette.get('colors', []))} assets={len(character.get('assets', []))} card={card.get('spec')}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
