# Standards mapping

There is no single authoritative character-file standard across animation, AI image generation and character-card tools. This repository therefore keeps three layers separate instead of forcing one format to do every job.

| Community format | What it is good at | Where it lives here |
|---|---|---|
| Animation model sheet | Human-readable design control: turnaround, expressions, outfit breakdown, palette | `sheets/`, `palette.json` |
| AI reference pack | Identity consistency for image/video models: separate canonical, face, back, turnaround and expression assets | `references/`, `prompts/reference-pack.md` |
| Character Card V3 | Machine-readable portability across CCv3 tools | `card/card.json` and packaged `card/medieval-girl.charx` (built via `tools/build_charx.py`) |

`character.json` is the repository's source of truth for facts, unknowns, provenance, asset status and rights flags. The CCv3 card is an export/interoperability layer, not the place to invent canon: unknown name, age and personality stay explicitly unknown there too.
