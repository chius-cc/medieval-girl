# Medieval Girl — Unofficial Character Reference

> **Unofficial / fan-made.** This repository documents an unnamed blonde anime character from NOBU's Kling 4.5 Preview test no. 15. It is not affiliated with NOBU or Kling, and it does not include the source video or extracted frames.

Chinese readers: see [README.zh-CN.md](README.zh-CN.md).

## What this is

There is no single community-wide character standard, so this repository combines the three formats that are actually used in practice:

1. **Animation model sheet** — turnaround views, expression sheet, outfit breakdown and a hex palette.
2. **AI reference pack** — separate single-image assets (`canonical`, face, back, turnaround, expressions) instead of relying only on one large collage.
3. **Character Card V3** — a machine-readable `card/card.json` for tools that support CCv3.

The canonical data file is [`character.json`](character.json), validated against [`schema/character.schema.json`](schema/character.schema.json). Colors live in [`palette.json`](palette.json). Provenance is in [`sources.md`](sources.md); rights and reuse limits are in [`NOTICE.md`](NOTICE.md).

## Current status (v1.0.1)

| Layer | Status |
|---|---|
| Character data (`character.json`) | Done |
| JSON Schema + validator | Done |
| Palette (`palette.json`, estimated) | Done |
| Identity / negative / reference-pack prompts | Done |
| Character Card V3 JSON + CHARX | Done, with 10 image assets incl. square avatar |
| Reference images | 9 ready (canonical, face, back, turnaround x4, expressions, outfit) |
| Model / expression / outfit sheets | All three sheets ready |
| CHARX package | Done — `card/medieval-girl.charx` |

## Known vs. unknown

Known from the source clip: the visual design, outfit, art style, medieval-town dance context, and the fact that the clip was a Kling 4.5 Preview line-melting test.

Not found in the source material checked as of 2026-12-25: an official name, age, height, species, occupation, backstory, personality, official reference sheet, or official prompt. Unknown fields are kept as `null` / `unknown` in the data instead of being filled with fanon. “金发大小姐” is recorded only as a Chinese fan nickname.

## Repository layout

```text
medieval-girl/
├── README.md
├── README.zh-CN.md
├── character.json
├── schema/character.schema.json
├── palette.json
├── references/          # single-image reference assets (9 ready)
├── sheets/              # human-readable sheets (3 ready)
├── prompts/             # identity, negative and reference-pack prompts
├── card/
│   ├── card.json        # Character Card V3 JSON
│   ├── avatar.png       # square avatar icon
│   └── medieval-girl.charx
├── docs/standards.md    # how the three community formats map to this repo
├── tools/
│   ├── validate.py
│   ├── build_sheets.py
│   └── build_charx.py
├── sources.md
├── NOTICE.md
└── CHANGELOG.md
```

## Build and validate

```bash
python3 tools/build_sheets.py
python3 tools/build_charx.py
python3 tools/validate.py
```

`tools/build_sheets.py` rebuilds `sheets/model-sheet.png` (at uniform turnaround scale) and `sheets/outfit-sheet.png` (with non-overlapping external labels and the estimated palette bar) from `references/` and `palette.json`. `tools/build_charx.py` deterministically packages `card/medieval-girl.charx` from `card/card.json` and the PNG assets.

`tools/validate.py` checks JSON syntax, required fields, cross-file version and palette sync, prompt file existence, ready-asset SHA-256 hashes and PNG dimensions, CCv3 identity fields, CHARX archive integrity, and the unofficial/no-source-media flags. If the `jsonschema` package is installed, it also validates `character.json` against the JSON Schema.

## Image asset policy

Images in `references/` and `sheets/` are fan-made reconstructions, not official art and not frames from the source video. Each approved image is listed in `character.json` with `origin: fan-made-reconstruction`, and visible deviations from the source design are documented in `assets[].notes`.
