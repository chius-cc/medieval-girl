# Medieval Girl — 非官方角色参考仓库

> **非官方 / 同人整理。** 本仓库整理的是 NOBU 的 Kling 4.5 Preview 第 15 号线条溶化测试视频中那位无官方名字的金发二次元角色。本仓库与 NOBU、Kling 无隶属关系，也不包含原视频或抽帧图片。

## 采用的公开标准

社区没有统一的单一权威格式，所以这里采用三层混合标准：

1. **动画 model sheet**：四视图 turnaround、表情表、服装拆解、hex 配色板。
2. **AI reference pack**：canonical 全身、脸部特写、背面、四视图、表情格拆成单张资产，而不是只依赖一张大拼图。
3. **Character Card V3**：`card/card.json` 供支持 CCv3 的工具读取。

机器可读主数据是 `character.json`，用 `schema/character.schema.json` 校验；配色在 `palette.json`；出处见 `sources.md`；版权与复用边界见 `NOTICE.md`。

## 当前状态（v1.0.1）

- 已完成：角色数据、schema、构建与校验脚本、估算配色、中英身份提示词、负面词、reference pack 生成规格、Character Card V3 JSON 与 CHARX 包。
- 参考图已登记 9 张：canonical 全身、脸部特写、背面图、四视图、表情格与服装拆解。
- model / expression / outfit 三张 sheet 与卡片头像均已登记，13 项资产全部 ready（`model-sheet.png` 与 `outfit-sheet.png` 可由 `tools/build_sheets.py` 统一尺寸与无遮挡标签重绘）。

## 已知与未知

原视频能确认的是外观、服装、画风和舞蹈场景。截至 2026-12-25，未找到官方名字、年龄、身高、种族、职业、背景、性格、官方设定图或官方提示词；这些字段在数据里保留为 `null` / `unknown`，不把同人设定写成官方设定。“金发大小姐”只作为中文粉丝昵称记录；所有重建图与原画的差异均记录在 `character.json` 的 `assets[].notes` 中。

## 构建与校验

```bash
python3 tools/build_sheets.py
python3 tools/build_charx.py
python3 tools/validate.py
```
