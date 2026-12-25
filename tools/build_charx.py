#!/usr/bin/env python3
"""Build card/medieval-girl.charx deterministically from card/card.json and repo PNG assets."""
from __future__ import annotations

import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CARD_JSON_PATH = ROOT / "card/card.json"
CHARX_PATH = ROOT / "card/medieval-girl.charx"
FIXED_ZIP_TIME = (2026, 12, 25, 0, 0, 0)
EMBEDDED_PREFIX = "embeded://"


def resolve_asset_source(uri: str) -> tuple[str, Path]:
    if not uri.startswith(EMBEDDED_PREFIX):
        raise ValueError(f"Unsupported asset URI (expected {EMBEDDED_PREFIX}...): {uri}")
    arcname = uri[len(EMBEDDED_PREFIX):]
    filename = Path(arcname).name
    if arcname == "assets/icon/images/avatar.png":
        src = ROOT / "card/avatar.png"
    else:
        src = ROOT / "references" / filename
    if not src.is_file():
        raise FileNotFoundError(f"Missing source file for {uri}: {src}")
    return arcname, src


def write_zip_entry(zf: zipfile.ZipFile, arcname: str, data: bytes) -> None:
    info = zipfile.ZipInfo(filename=arcname, date_time=FIXED_ZIP_TIME)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o644 << 16
    zf.writestr(info, data)


def main() -> int:
    card_bytes = CARD_JSON_PATH.read_bytes()
    card = json.loads(card_bytes.decode("utf-8"))
    assets = card.get("data", {}).get("assets", [])
    if not assets:
        print("[FAIL] card/card.json contains no assets", file=sys.stderr)
        return 1

    resolved: list[tuple[str, Path]] = []
    seen_arcnames: set[str] = set()
    for asset in assets:
        uri = asset.get("uri", "")
        arcname, src = resolve_asset_source(uri)
        if arcname in seen_arcnames:
            raise ValueError(f"Duplicate embedded asset path in card.json: {arcname}")
        seen_arcnames.add(arcname)
        resolved.append((arcname, src))

    tmp_path = CHARX_PATH.with_suffix(".charx.tmp")
    with zipfile.ZipFile(tmp_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        write_zip_entry(zf, "card.json", card_bytes)
        for arcname, src in resolved:
            write_zip_entry(zf, arcname, src.read_bytes())

    tmp_path.replace(CHARX_PATH)
    print(f"[OK] Built {CHARX_PATH.relative_to(ROOT)} ({CHARX_PATH.stat().st_size} bytes, {1 + len(resolved)} entries)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
