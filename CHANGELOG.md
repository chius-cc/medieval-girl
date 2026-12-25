# Changelog

## 1.0.1 — 2026-12-25

- Added `tools/build_sheets.py` and rebuilt `sheets/model-sheet.png` (normalizing all four turnaround views to a uniform character height with aligned baselines and named palette swatches) and `sheets/outfit-sheet.png` (moving all item labels outside garment silhouettes and adding the named estimated palette bar).
- Added `tools/build_charx.py` to deterministically rebuild `card/medieval-girl.charx` from `card/card.json` and the PNG assets.
- Upgraded `tools/validate.py` to verify cross-file version and palette sync, prompt file existence, SHA-256 hashes and PNG dimensions for all ready assets, and `card/medieval-girl.charx` archive integrity.
- Updated `schema/character.schema.json` `$id` and added explicit property schemas for `assets[]` metadata (`approved_date`, `sha256`, `width`, `height`, `notes`) and `prompts`.
- Synced source boot details (low chunky heels and outer cuff ribbon bows) across `character.json`, `card/card.json`, and `prompts/`, replaced `high heels` with `stiletto heels` in `prompts/negative.md`, and documented remaining reconstruction deviations in `character.json` `assets[].notes`.
- Updated `palette.json` version to `1.0.1` and cleaned up stale v0.1.0/v1.0.0 wording across `README.md`, `README.zh-CN.md`, `sheets/README.md`, `docs/standards.md`, `card/README.md`, and `sources.md`.

## 1.0.0 — 2026-12-25

- Approved and registered `sheets/outfit-sheet.png`.
- Derived `card/avatar.png` by square-cropping the approved face close-up; it is now the Character Card V3 icon asset (10 assets in CHARX).
- All 13 planned assets are ready. Repository renamed to `medieval-girl` before publication.

## 0.5.0 — 2026-12-25

- Approved and registered `sheets/expression-sheet.png` and `references/outfit-breakdown.png`.
- Character Card V3 / CHARX now carry 9 image assets.
- Assembled `sheets/outfit-sheet-draft.png` from the approved outfit breakdown; awaiting review before promotion.
- Card avatar remains planned (to be derived from the approved face close-up).

## 0.4.0 — 2026-12-25

- Approved and registered `references/expressions-grid.png` (neutral, gentle smile, laugh, surprise, wink, pout).
- Character Card V3 / CHARX now carry 8 image assets.
- Assembled `sheets/expression-sheet-draft.png` from the approved grid; awaiting review before promotion.
- Outfit breakdown and outfit sheet remain planned.

## 0.3.1 — 2026-12-25

- Promoted the approved model sheet to `sheets/model-sheet.png` and marked it ready.

## 0.3.0 — 2026-12-25

- Approved and registered the four turnaround views: front, three-quarter, side and back (converted from the exact approved drafts; deviation notes recorded in `character.json`).
- Character Card V3 / CHARX now carry 7 image assets.
- Assembled `sheets/model-sheet-draft.png` from the approved turnaround views and estimated palette; awaiting review before promotion.
- Expressions grid, outfit breakdown and expression/outfit sheets remain planned.

## 0.2.0 — 2026-12-25

- Approved and registered the first three fan-made reference images: `references/canonical-fullbody.png`, `references/face-closeup.png`, `references/back-view.png` (batch 02, converted from the exact approved drafts; deviation notes recorded in `character.json`).
- Character Card V3 now references the approved assets, and `card/medieval-girl.charx` is packaged.
- Turnaround views, expressions grid, outfit breakdown and sheets remain planned.

## 0.1.0 — 2026-12-25

- Initial unofficial character data, JSON Schema, estimated palette, prompts, sources, notice and Character Card V3 JSON.
- Reference images, sheets, avatar and CHARX package are planned, not included yet.
