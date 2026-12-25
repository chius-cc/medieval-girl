<div align="right">
  <a href="#readme">English</a> | <a href="./README.zh-CN.md">简体中文</a>
</div>

<div align="center">

<img src="./card/avatar.png" width="64" height="64" alt="Medieval Girl" />

# Medieval Girl

Unofficial character reference pack, model sheets, and Character Card V3 (`CHARX`) documenting the unnamed blonde anime character from NOBU's Kling 4.5 Preview test no. 15.

[![Notice](https://img.shields.io/badge/rights-unofficial%20%7C%20see%20NOTICE-d97706.svg)](NOTICE.md)
[![Version](https://img.shields.io/badge/version-1.0.1-2ea44f.svg)](CHANGELOG.md)
[![CCv3](https://img.shields.io/badge/CCv3-CHARX%20%2B%20JSON-6366f1.svg)](card/README.md)
[![Assets](https://img.shields.io/badge/assets-13%20ready-0f766e.svg)](character.json)
[![Python](https://img.shields.io/badge/Python-3.11+-3776ab?logo=python&logoColor=white)](tools/validate.py)

[Model Sheet](./sheets/model-sheet.png) · [Character Data](./character.json) · [Sources](./sources.md) · [Notice](./NOTICE.md) · [Issues](https://github.com/chius-cc/medieval-girl/issues)

</div>

<p align="center">
  <img src="./sheets/model-sheet.png" alt="Medieval Girl Unofficial Model Sheet" width="90%">
</p>

> **Unofficial / Fan-Made.** This repository documents an unnamed blonde anime character from [NOBU's (`@nbykos`) Kling 4.5 Preview test no. 15](https://x.com/nbykos/status/2133852341086699979). It is not affiliated with NOBU, Kling, Kuaishou, or X, and includes no source video or extracted frames.

| Canonical Full-Body | Expression Sheet | Outfit & Palette Sheet |
| :---: | :---: | :---: |
| <img src="./references/canonical-fullbody.png" alt="Canonical Full-Body" width="220"> | <img src="./sheets/expression-sheet.png" alt="Expression Sheet" width="260"> | <img src="./sheets/outfit-sheet.png" alt="Outfit and Palette Sheet" width="320"> |

## ✨ Highlights

- **Three-Layer Standard**: Combines an animation model sheet ([`sheets/`](./sheets/README.md) + [`palette.json`](./palette.json)), an AI single-image reference pack ([`references/`](./references/README.md) + [`prompts/`](./prompts/reference-pack.md)), and a portable Character Card V3 export ([`card/card.json`](./card/card.json) + `card/medieval-girl.charx`).
- **Strict Canon vs. Fanon Boundary**: Keeps unknown fields (`canonical_name`, `age`, `height_cm`, `species`, `occupation`, `personality.official`) explicitly `null` / `unknown` instead of inventing canon; records `"金发大小姐"` solely as a Chinese fan nickname.
- **Single-Image Identity Anchors**: Separates canonical full-body, face close-up, back view, 4-angle turnaround, 2×3 expressions, and outfit breakdown into standalone assets rather than relying only on one collage.
- **Reproducible Builds & Validation**: Includes [`tools/build_sheets.py`](./tools/build_sheets.py) for uniform-scale sheet assembly, [`tools/build_charx.py`](./tools/build_charx.py) for deterministic CHARX packaging, and [`tools/validate.py`](./tools/validate.py) for SHA-256, PNG dimensions, cross-file version/palette sync, and CHARX integrity checks.

## 📦 Included Assets (v1.0.1)

| Layer | Status | Details |
|---|---|---|
| Character profile & schema | Ready | [`character.json`](./character.json) + [`schema/character.schema.json`](./schema/character.schema.json) |
| Estimated color palette | Ready | [`palette.json`](./palette.json) (13 estimated swatches) |
| Prompt specifications | Ready | [`identity.en.md`](./prompts/identity.en.md), [`identity.zh-CN.md`](./prompts/identity.zh-CN.md), [`negative.md`](./prompts/negative.md), [`reference-pack.md`](./prompts/reference-pack.md) |
| Single-image references | 9 ready | Canonical, face, back, turnaround ×4, expressions grid, outfit breakdown |
| Human-readable sheets | 3 ready | `model-sheet.png`, `expression-sheet.png`, `outfit-sheet.png` |
| Character Card V3 | Ready | [`card/card.json`](./card/card.json), [`card/avatar.png`](./card/avatar.png), `card/medieval-girl.charx` (10 embedded assets) |

**Known vs. unknown**: Visual design, outfit details, watercolor ink style, and medieval-town dance context are documented from the source clip; as of `2026-12-25`, no official name, age, height, species, occupation, backstory, official reference sheet, or official prompt was found. All reconstruction images are fan-made, and known visual deviations from the source clip are recorded per asset in `character.json` (`assets[].notes`).

## 🚀 Quick Start

### Prerequisites

- **Python 3.11+** (both `tools/validate.py` and `tools/build_charx.py` use the Python standard library only)
- **Pillow** (only required when regenerating sheets via `tools/build_sheets.py`; optional `jsonschema` enables JSON Schema validation in `tools/validate.py`)

### Validate & Rebuild

```bash
# 1. Clone repository
git clone https://github.com/chius-cc/medieval-girl.git
cd medieval-girl

# 2. Validate data, hashes, PNG dimensions, and CHARX integrity
python3 tools/validate.py

# 3. Optional: rebuild sheets and CHARX archive
python3 tools/build_sheets.py
python3 tools/build_charx.py
```

## 🗂️ Repository Layout

```text
medieval-girl/
├── README.md
├── README.zh-CN.md
├── character.json                 # Canonical facts, provenance, asset hashes, rights flags
├── palette.json                   # 13 estimated hex colors
├── schema/
│   └── character.schema.json      # JSON Schema (Draft 2020-12)
├── references/                    # 9 standalone fan-made reference images
├── sheets/                        # 3 assembled sheets (model, expression, outfit & palette)
├── prompts/                       # Identity (EN / zh-CN), negative, and reference-pack specs
├── card/
│   ├── card.json                  # Character Card V3 JSON
│   ├── avatar.png                 # 1024x1024 avatar cropped from approved face close-up
│   └── medieval-girl.charx        # Packaged CCv3 archive with 10 embedded PNG assets
├── docs/
│   └── standards.md               # Mapping across model sheet, AI pack, and CCv3
├── tools/
│   ├── validate.py                # Integrity and metadata validator
│   ├── build_sheets.py            # Rebuilds model-sheet.png and outfit-sheet.png
│   └── build_charx.py             # Deterministic CHARX builder
├── sources.md                     # Primary and community source links
├── NOTICE.md                      # Rights and reuse boundaries
└── CHANGELOG.md
```

## 📄 Notice & Rights

This repository is an unofficial fan documentation and reconstruction project. All character design rights and source media belong to the original creator (`NOBU / @nbykos`) and respective rights holders. No license is granted to the character design, source media, or fan-made reconstruction images. Read [`NOTICE.md`](./NOTICE.md) and [`sources.md`](./sources.md) before reusing any material.

---

<div align="center">
  <sub>Curated with ❤️ by <a href="https://chius.cc">Chius</a></sub>
</div>
