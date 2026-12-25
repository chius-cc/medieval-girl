<div align="right">
  <a href="./README.md">English</a> | <a href="#readme">简体中文</a>
</div>

<div align="center">

<img src="./card/avatar.png" width="64" height="64" alt="Medieval Girl" />

# Medieval Girl

针对 NOBU 的 Kling 4.5 Preview 第 15 号线条溶化测试视频中无名金发角色整理的非官方角色参考包、三视图设定表与 Character Card V3（`CHARX`）。

[![Notice](https://img.shields.io/badge/rights-unofficial%20%7C%20see%20NOTICE-d97706.svg)](NOTICE.md)
[![Version](https://img.shields.io/badge/version-1.0.1-2ea44f.svg)](CHANGELOG.md)
[![CCv3](https://img.shields.io/badge/CCv3-CHARX%20%2B%20JSON-6366f1.svg)](card/README.md)
[![Assets](https://img.shields.io/badge/assets-13%20ready-0f766e.svg)](character.json)
[![Python](https://img.shields.io/badge/Python-3.11+-3776ab?logo=python&logoColor=white)](tools/validate.py)

[设定总表](./sheets/model-sheet.png) · [角色数据](./character.json) · [来源记录](./sources.md) · [版权声明](./NOTICE.md) · [Issues](https://github.com/chius-cc/medieval-girl/issues)

</div>

<p align="center">
  <img src="./sheets/model-sheet.png" alt="Medieval Girl 非官方设定总表" width="90%">
</p>

> **非官方 / 同人整理。** 本仓库记录的是 [NOBU（`@nbykos`）的 Kling 4.5 Preview 第 15 号测试视频](https://x.com/nbykos/status/2133852341086699979) 中登场的无官方命名金发二次元角色。本仓库与 NOBU、Kling、快手或 X 无任何隶属关系，也不包含原视频或抽帧图片。

| 标准全身参考 | 表情设定表 | 服装拆解与色板 |
| :---: | :---: | :---: |
| <img src="./references/canonical-fullbody.png" alt="标准全身参考" width="220"> | <img src="./sheets/expression-sheet.png" alt="表情设定表" width="260"> | <img src="./sheets/outfit-sheet.png" alt="服装拆解与色板" width="320"> |

## ✨ 核心特性

- **三层混合公开标准**：同时涵盖动画 Model Sheet（[`sheets/`](./sheets/README.md) 与 [`palette.json`](./palette.json)）、AI 单图参考包（[`references/`](./references/README.md) 与 [`prompts/`](./prompts/reference-pack.md)）以及可跨工具导入的 Character Card V3（[`card/card.json`](./card/card.json) 与 `card/medieval-girl.charx`）。
- **严守官方与同人边界**：将未知字段（`canonical_name`、`age`、`height_cm`、`species`、`occupation`、`personality.official`）明确保持为 `null` 或 `unknown`，不把观感臆测写成官方设定；「金发大小姐」仅作为中文社区昵称记录。
- **独立单图身份锚点**：将标准全身、脸部特写、背面视图、四向转身视图、六宫格表情与服装拆解拆分为独立图像资产，避免只依赖单张大图拼接带来的分辨率与特征漂移。
- **可复现构建与全量校验**：提供 [`tools/build_sheets.py`](./tools/build_sheets.py) 统一四视图等高拼图与无遮挡标签排版、[`tools/build_charx.py`](./tools/build_charx.py) 确定性打包 `CHARX`，以及 [`tools/validate.py`](./tools/validate.py) 校对 SHA-256、PNG 尺寸、跨文件版本/色板对齐和 `CHARX` 内嵌一致性。

## 📦 资产与状态（v1.0.1）

| 层级 | 状态 | 说明 |
|---|---|---|
| 角色主数据与 Schema | 已完成 | [`character.json`](./character.json) + [`schema/character.schema.json`](./schema/character.schema.json) |
| 估算配色板 | 已完成 | [`palette.json`](./palette.json)（13 个从原视频估算的色值） |
| 提示词规范 | 已完成 | [`identity.en.md`](./prompts/identity.en.md)、[`identity.zh-CN.md`](./prompts/identity.zh-CN.md)、[`negative.md`](./prompts/negative.md)、[`reference-pack.md`](./prompts/reference-pack.md) |
| 单图参考包 | 9 张就绪 | 标准全身、脸部特写、背面、四视图、表情格、服装拆解 |
| 人类可读设定表 | 3 张就绪 | `model-sheet.png`、`expression-sheet.png`、`outfit-sheet.png` |
| Character Card V3 | 已完成 | [`card/card.json`](./card/card.json)、[`card/avatar.png`](./card/avatar.png)、`card/medieval-girl.charx`（内嵌 10 张 PNG） |

**已知与未知**：原视频可确认的内容包括角色外观、服装细节、水彩墨线画风与中世纪城镇跳舞场景；截至 `2026-12-25`，未找到官方姓名、年龄、身高、种族、职业、背景故事、官方设定图或官方提示词。所有参考图均为同人重建作品，已知的画面偏差均逐项记录在 `character.json` 的 `assets[].notes` 中。

## 🚀 快速开始

### 前置要求

- **Python 3.11+**（`tools/validate.py` 与 `tools/build_charx.py` 仅依赖 Python 标准库）
- **Pillow**（仅在使用 `tools/build_sheets.py` 重新拼合设定表时需要；如安装 `jsonschema`，`tools/validate.py` 还会额外执行 JSON Schema 校验）

### 校验与重建

```bash
# 1. 克隆仓库
git clone https://github.com/chius-cc/medieval-girl.git
cd medieval-girl

# 2. 校验数据、哈希、PNG 尺寸与 CHARX 包完整性
python3 tools/validate.py

# 3. 可选：重新生成设定表与 CHARX 包
python3 tools/build_sheets.py
python3 tools/build_charx.py
```

## 🗂️ 仓库结构

```text
medieval-girl/
├── README.md                      # 英文主说明文档
├── README.zh-CN.md                # 简体中文说明文档
├── character.json                 # 角色事实数据、来源、资产哈希与权限标记
├── palette.json                   # 13 个估算配色
├── schema/
│   └── character.schema.json      # JSON Schema (Draft 2020-12)
├── references/                    # 9 张独立同人重建参考图
├── sheets/                        # 3 张组合设定表（四视图、表情、服装与色板）
├── prompts/                       # 中英身份提示词、负面词与生成规范
├── card/
│   ├── card.json                  # Character Card V3 JSON
│   ├── avatar.png                 # 从脸部特写裁剪的 1024x1024 方形头像
│   └── medieval-girl.charx        # 内嵌 10 张 PNG 资产的 CCv3 压缩包
├── docs/
│   └── standards.md               # 三套社区格式的职责映射说明
├── tools/
│   ├── validate.py                # 数据、文件哈希与 CHARX 一致性校验脚本
│   ├── build_sheets.py            # 重建 model-sheet.png 与 outfit-sheet.png
│   └── build_charx.py             # 确定性打包 medieval-girl.charx
├── sources.md                     # 原帖与社区衍生来源记录
├── NOTICE.md                      # 版权归属与复用边界声明
└── CHANGELOG.md                   # 变更日志
```

## 📄 版权与声明

本项目为非官方同人资料整理与形象重建工程。角色设计及原始视频的全部权利归原作者 `NOBU (@nbykos)` 及各自权利方所有，本仓库不对角色设计、原视频或同人重建图像授予任何开源或商用许可。使用前请先阅读 [`NOTICE.md`](./NOTICE.md) 与 [`sources.md`](./sources.md)。

---

<div align="center">
  <sub>Curated with ❤️ by <a href="https://chius.cc">Chius</a></sub>
</div>
