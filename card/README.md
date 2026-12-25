# Character Card V3

`card.json` is a Character Card V3 JSON export (`spec: chara_card_v3`, `spec_version: 3.0`).

It intentionally leaves scenario, first message and example dialogue empty: no canonical dialogue or personality profile was found.

`medieval-girl.charx` is the packaged form (rebuilt deterministically via `../tools/build_charx.py`): `card.json` at the zip root, with the square avatar (cropped from the approved face close-up) as the icon asset and the canonical/face/back/turnaround/expressions/outfit references as other image assets under the CCv3 asset folders. Asset URIs in `card.json` use the spec spelling `embeded://`.
