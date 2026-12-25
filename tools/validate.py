#!/usr/bin/env python3
"""Validate the medieval-girl repository data, assets, prompts, and CHARX package.

Stdlib-only by default. If jsonschema is installed, character.json is also
validated against schema/character.schema.json.
"""
import hashlib
import json
import re
import struct
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEX = re.compile(r"^#[0-9A-Fa-f]{6}$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
ASSET_STATUSES = {"planned", "ready", "deprecated"}
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EMBEDDED_PREFIX = "embeded://"


def load_json(rel: str) -> dict:
    with (ROOT / rel).open(encoding="utf-8") as f:
        return json.load(f)


def resolve_charx_source(uri: str) -> tuple[str, Path]:
    arcname = uri[len(EMBEDDED_PREFIX):]
    if arcname == "assets/icon/images/avatar.png":
        return arcname, ROOT / "card/avatar.png"
    return arcname, ROOT / "references" / Path(arcname).name


def main() -> int:
    errors = []
    character = load_json("character.json")
    card = load_json("card/card.json")
    load_json("schema/character.schema.json")

    palette_rel = character.get("palette_file")
    if not palette_rel or not (ROOT / palette_rel).is_file():
        errors.append(f"palette_file missing: {palette_rel}")
        palette = {}
    else:
        palette = load_json(palette_rel)

    for key in ["schema_version", "id", "version", "status", "identity", "provenance", "appearance", "assets", "rights"]:
        if key not in character:
            errors.append(f"character.json missing {key}")
    if character.get("status") != "unofficial-fan-made":
        errors.append("character.json status must be unofficial-fan-made")
    if character.get("canonical_name") is not None:
        errors.append("canonical_name must stay null until an official name is sourced")

    char_ver = character.get("version")
    pal_ver = palette.get("version")
    card_ver = card.get("data", {}).get("character_version")
    if not (char_ver and char_ver == pal_ver == card_ver):
        errors.append(
            f"version mismatch across files: character={char_ver}, palette={pal_ver}, card={card_ver}"
        )

    rights = character.get("rights", {})
    if rights.get("unofficial") is not True:
        errors.append("rights.unofficial must be true")
    if rights.get("source_media_included") is not False:
        errors.append("rights.source_media_included must be false")
    if rights.get("character_design_license_granted") is not False:
        errors.append("rights.character_design_license_granted must be false")

    colors = palette.get("colors", [])
    for color in colors:
        if not HEX.match(color.get("hex", "")):
            errors.append(f"palette color {color.get('name')} has invalid hex {color.get('hex')}")
    if len(colors) < 8:
        errors.append("palette should contain at least 8 colors")
    card_palette = card.get("data", {}).get("extensions", {}).get("palette")
    if colors != card_palette:
        errors.append("card/card.json extensions.palette does not match palette.json colors")

    prompts = character.get("prompts", {})
    if not prompts:
        errors.append("character.json prompts map must not be empty")
    for key, rel in prompts.items():
        if not isinstance(rel, str) or not (ROOT / rel).is_file():
            errors.append(f"prompt file missing for {key}: {rel}")

    for asset in character.get("assets", []):
        asset_id = asset.get("id")
        status = asset.get("status")
        rel = asset.get("path", "")
        if status not in ASSET_STATUSES:
            errors.append(f"asset {asset_id} has invalid status {status}")
            continue
        if status != "ready":
            continue
        path = ROOT / rel
        if not path.is_file():
            errors.append(f"ready asset missing file: {rel}")
            continue

        raw = path.read_bytes()
        expected_sha = asset.get("sha256")
        if not isinstance(expected_sha, str) or not SHA256_RE.match(expected_sha):
            errors.append(f"ready asset {asset_id} missing valid sha256")
        else:
            actual_sha = hashlib.sha256(raw).hexdigest()
            if actual_sha != expected_sha:
                errors.append(f"asset {asset_id} sha256 mismatch: {actual_sha} != {expected_sha}")

        if path.suffix.lower() == ".png":
            if not raw.startswith(PNG_SIGNATURE) or len(raw) < 24:
                errors.append(f"asset {asset_id} is not a valid PNG: {rel}")
            else:
                actual_w, actual_h = struct.unpack(">II", raw[16:24])
                if asset.get("width") != actual_w or asset.get("height") != actual_h:
                    errors.append(
                        f"asset {asset_id} dimensions mismatch: {actual_w}x{actual_h} != {asset.get('width')}x{asset.get('height')}"
                    )

    if card.get("spec") != "chara_card_v3" or card.get("spec_version") != "3.0":
        errors.append("card/card.json must be Character Card V3 spec_version 3.0")
    if not card.get("data", {}).get("source"):
        errors.append("card/card.json must list source URLs")

    charx_path = ROOT / "card/medieval-girl.charx"
    if not charx_path.is_file():
        errors.append("missing card/medieval-girl.charx")
    else:
        try:
            with zipfile.ZipFile(charx_path) as zf:
                names = set(zf.namelist())
                if "card.json" not in names:
                    errors.append("card/medieval-girl.charx missing card.json")
                else:
                    embedded_card = json.loads(zf.read("card.json").decode("utf-8"))
                    if embedded_card != card:
                        errors.append("card/medieval-girl.charx embedded card.json differs from card/card.json")
                for asset in card.get("data", {}).get("assets", []):
                    uri = asset.get("uri", "")
                    if not uri.startswith(EMBEDDED_PREFIX):
                        errors.append(f"unsupported CHARX asset URI: {uri}")
                        continue
                    arcname, src_path = resolve_charx_source(uri)
                    if arcname not in names:
                        errors.append(f"card/medieval-girl.charx missing entry: {arcname}")
                    elif not src_path.is_file():
                        errors.append(f"CHARX source file missing: {src_path.relative_to(ROOT)}")
                    elif zf.read(arcname) != src_path.read_bytes():
                        errors.append(f"card/medieval-girl.charx entry {arcname} bytes differ from {src_path.relative_to(ROOT)}")
        except zipfile.BadZipFile:
            errors.append("card/medieval-girl.charx is not a valid zip archive")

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
    print(f"[OK] character v{char_ver} palette={len(colors)} assets={len(character.get('assets', []))} card={card.get('spec')} charx=ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
