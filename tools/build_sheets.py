#!/usr/bin/env python3
"""Rebuild human-readable model and outfit sheets from approved reference assets.

Generates:
  - sheets/model-sheet.png
  - sheets/outfit-sheet.png
"""
from __future__ import annotations

import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent

BG_HEX = "#F7F1E6"
CARD_BORDER_HEX = "#DDD3C4"
TEXT_PRIMARY_HEX = "#2B2622"
TEXT_SECONDARY_HEX = "#6B6157"
GUIDE_LINE_HEX = "#DED5C8"
PILL_BG_HEX = "#FDFBF7"
PILL_BORDER_HEX = "#CBBFA9"

INK_THRESHOLD = 140


def hex_to_rgb(value: str) -> tuple[int, int, int]:
    value = value.lstrip("#")
    return (int(value[0:2], 16), int(value[2:4], 16), int(value[4:6], 16))


def load_font(size: int, bold: bool = False) -> ImageFont.ImageFont | ImageFont.FreeTypeFont:
    candidates = [
        ("/System/Library/Fonts/HelveticaNeue.ttc", 1 if bold else 0),
        ("/System/Library/Fonts/Helvetica.ttc", 1 if bold else 0),
        ("/Library/Fonts/Arial.ttf", 0),
    ]
    for path, idx in candidates:
        if Path(path).exists():
            try:
                return ImageFont.truetype(path, size, index=idx)
            except OSError:
                continue
    return ImageFont.load_default()


def find_ink_bbox(im: Image.Image, region: tuple[int, int, int, int] | None = None) -> tuple[int, int, int, int]:
    """Return (min_x, min_y, max_x, max_y) of dark ink outline pixels."""
    rgb = im.convert("RGB")
    w, h = rgb.size
    x0, y0, x1, y1 = region if region is not None else (0, 0, w, h)
    px = rgb.load()
    min_x, min_y, max_x, max_y = x1, y1, x0 - 1, y0 - 1
    for y in range(y0, y1):
        for x in range(x0, x1):
            r, g, b = px[x, y]
            if r < INK_THRESHOLD and g < INK_THRESHOLD and b < INK_THRESHOLD:
                if x < min_x:
                    min_x = x
                if y < min_y:
                    min_y = y
                if x > max_x:
                    max_x = x
                if y > max_y:
                    max_y = y
    if max_x < min_x or max_y < min_y:
        raise ValueError("No dark ink pixels found in region")
    return (min_x, min_y, max_x, max_y)


def median_border_color(im: Image.Image) -> tuple[int, int, int]:
    rgb = im.convert("RGB")
    w, h = rgb.size
    samples = []
    for x in range(10, w - 10, 40):
        samples.append(rgb.getpixel((x, 10)))
        samples.append(rgb.getpixel((x, h - 11)))
    for y in range(10, h - 10, 40):
        samples.append(rgb.getpixel((10, y)))
        samples.append(rgb.getpixel((w - 11, y)))
    rs = sorted(c[0] for c in samples)
    gs = sorted(c[1] for c in samples)
    bs = sorted(c[2] for c in samples)
    mid = len(samples) // 2
    return (rs[mid], gs[mid], bs[mid])


def draw_palette_grid(
    draw: ImageDraw.ImageDraw,
    colors: list[dict],
    x0: int,
    y0: int,
    total_width: int,
    cols: int,
    swatch_h: int,
    row_gap: int,
    col_gap: int,
    name_font: ImageFont.ImageFont | ImageFont.FreeTypeFont,
    hex_font: ImageFont.ImageFont | ImageFont.FreeTypeFont,
) -> None:
    text_primary = hex_to_rgb(TEXT_PRIMARY_HEX)
    text_secondary = hex_to_rgb(TEXT_SECONDARY_HEX)
    border_rgb = hex_to_rgb(CARD_BORDER_HEX)

    cell_w = (total_width - col_gap * (cols - 1)) / cols
    row_h = swatch_h + 52

    for idx, color in enumerate(colors):
        row = idx // cols
        col = idx % cols
        cx0 = round(x0 + col * (cell_w + col_gap))
        cx1 = round(cx0 + cell_w)
        cy0 = y0 + row * (row_h + row_gap)
        cy1 = cy0 + swatch_h

        swatch_rgb = hex_to_rgb(color["hex"])
        draw.rectangle([cx0, cy0, cx1, cy1], fill=swatch_rgb, outline=border_rgb, width=1)
        draw.text((cx0, cy1 + 8), color["name"], fill=text_primary, font=name_font)
        draw.text((cx0, cy1 + 30), color["hex"].upper(), fill=text_secondary, font=hex_font)


def render_uniform_turnaround_panel(
    src_path: Path,
    panel_w: int,
    panel_h: int,
    target_char_h: int,
    top_pad: int,
) -> tuple[Image.Image, tuple[int, int, int, int]]:
    """Scale a turnaround image so its ink height equals target_char_h and place it in a uniform panel."""
    src = Image.open(src_path).convert("RGB")
    ix0, iy0, ix1, iy1 = find_ink_bbox(src)
    ink_h = iy1 - iy0
    scale = target_char_h / ink_h

    scaled_w = round(src.width * scale)
    scaled_h = round(src.height * scale)
    scaled = src.resize((scaled_w, scaled_h), Image.Resampling.LANCZOS)

    # Re-measure ink bbox on the resized image for sub-pixel-accurate alignment
    six0, siy0, six1, siy1 = find_ink_bbox(scaled)
    char_cx = (six0 + six1) / 2.0

    fill_rgb = median_border_color(src)
    panel = Image.new("RGB", (panel_w, panel_h), fill_rgb)
    paste_x = round(panel_w / 2.0 - char_cx)
    paste_y = round(top_pad - siy0)
    panel.paste(scaled, (paste_x, paste_y))

    panel_ink = find_ink_bbox(panel)
    return panel, panel_ink


def build_model_sheet(palette: list[dict]) -> dict:
    canvas_w, canvas_h = 4060, 1920
    margin_x = 90
    panel_gap = 64
    panel_w = (canvas_w - 2 * margin_x - 3 * panel_gap) // 4  # 923
    panel_h = 1440
    panel_y0 = 148
    target_char_h = 1280
    top_pad = 80

    views = [
        ("FRONT", ROOT / "references/turnaround-front.png"),
        ("THREE-QUARTER", ROOT / "references/turnaround-three-quarter.png"),
        ("SIDE", ROOT / "references/turnaround-side.png"),
        ("BACK", ROOT / "references/turnaround-back.png"),
    ]

    canvas = Image.new("RGB", (canvas_w, canvas_h), hex_to_rgb(BG_HEX))
    draw = ImageDraw.Draw(canvas)

    title_font = load_font(42, bold=True)
    subtitle_font = load_font(22, bold=False)
    view_font = load_font(26, bold=True)
    section_font = load_font(26, bold=True)
    swatch_name_font = load_font(19, bold=True)
    swatch_hex_font = load_font(18, bold=False)

    text_primary = hex_to_rgb(TEXT_PRIMARY_HEX)
    text_secondary = hex_to_rgb(TEXT_SECONDARY_HEX)
    border_rgb = hex_to_rgb(CARD_BORDER_HEX)
    guide_rgb = hex_to_rgb(GUIDE_LINE_HEX)

    draw.text((margin_x, 42), "Medieval Girl — Unofficial Model Sheet", fill=text_primary, font=title_font)
    draw.text(
        (margin_x, 96),
        "Fan-made reconstruction · Not official art · Uniform scale · Colors estimated",
        fill=text_secondary,
        font=subtitle_font,
    )

    panel_inks = []
    for idx, (label, path) in enumerate(views):
        px0 = margin_x + idx * (panel_w + panel_gap)
        panel, p_ink = render_uniform_turnaround_panel(
            src_path=path,
            panel_w=panel_w,
            panel_h=panel_h,
            target_char_h=target_char_h,
            top_pad=top_pad,
        )
        canvas.paste(panel, (px0, panel_y0))

        # Subtle alignment hairlines across each panel at shared top & bottom baselines
        guide_top = panel_y0 + top_pad
        guide_bot = panel_y0 + top_pad + target_char_h
        draw.line([(px0 + 18, guide_top), (px0 + panel_w - 18, guide_top)], fill=guide_rgb, width=1)
        draw.line([(px0 + 18, guide_bot), (px0 + panel_w - 18, guide_bot)], fill=guide_rgb, width=1)
        draw.rectangle([px0, panel_y0, px0 + panel_w - 1, panel_y0 + panel_h - 1], outline=border_rgb, width=2)

        tb = draw.textbbox((0, 0), label, font=view_font)
        tw = tb[2] - tb[0]
        draw.text((px0 + (panel_w - tw) / 2, panel_y0 + panel_h + 18), label, fill=text_primary, font=view_font)

        panel_inks.append({
            "view": label,
            "top": panel_y0 + p_ink[1],
            "bottom": panel_y0 + p_ink[3],
            "height": p_ink[3] - p_ink[1],
        })

    # Verify strict baseline alignment across all 4 turnaround panels
    tops = [p["top"] for p in panel_inks]
    bots = [p["bottom"] for p in panel_inks]
    if max(tops) - min(tops) > 2 or max(bots) - min(bots) > 2:
        raise RuntimeError(f"Turnaround baselines misaligned: {panel_inks}")

    palette_y = panel_y0 + panel_h + 84
    draw.text((margin_x, palette_y), "Palette (estimated)", fill=text_primary, font=section_font)
    draw_palette_grid(
        draw=draw,
        colors=palette,
        x0=margin_x,
        y0=palette_y + 42,
        total_width=canvas_w - 2 * margin_x,
        cols=len(palette),
        swatch_h=44,
        row_gap=0,
        col_gap=14,
        name_font=swatch_name_font,
        hex_font=swatch_hex_font,
    )

    out_path = ROOT / "sheets/model-sheet.png"
    canvas.save(out_path, format="PNG", optimize=True)
    return {"path": str(out_path), "size": (canvas_w, canvas_h), "panel_inks": panel_inks}


def build_outfit_sheet(palette: list[dict]) -> dict:
    src = Image.open(ROOT / "references/outfit-breakdown.png").convert("RGB")
    src_w, src_h = src.size  # 1792 x 1344

    margin_x = 64
    card_x0 = margin_x
    card_y0 = 148
    canvas_w = src_w + 2 * margin_x  # 1920
    palette_section_y = card_y0 + src_h + 36
    canvas_h = palette_section_y + 266  # 1794

    canvas = Image.new("RGB", (canvas_w, canvas_h), hex_to_rgb(BG_HEX))
    draw = ImageDraw.Draw(canvas)

    title_font = load_font(38, bold=True)
    subtitle_font = load_font(20, bold=False)
    pill_font = load_font(18, bold=True)
    section_font = load_font(24, bold=True)
    swatch_name_font = load_font(18, bold=True)
    swatch_hex_font = load_font(17, bold=False)

    text_primary = hex_to_rgb(TEXT_PRIMARY_HEX)
    text_secondary = hex_to_rgb(TEXT_SECONDARY_HEX)
    border_rgb = hex_to_rgb(CARD_BORDER_HEX)
    pill_bg = hex_to_rgb(PILL_BG_HEX)
    pill_border = hex_to_rgb(PILL_BORDER_HEX)

    draw.text((margin_x, 38), "Medieval Girl — Unofficial Outfit & Palette Sheet", fill=text_primary, font=title_font)
    draw.text(
        (margin_x, 90),
        "Fan-made reconstruction · Not official art · Labels outside item silhouettes · Colors estimated",
        fill=text_secondary,
        font=subtitle_font,
    )

    canvas.paste(src, (card_x0, card_y0))
    draw.rectangle([card_x0, card_y0, card_x0 + src_w - 1, card_y0 + src_h - 1], outline=border_rgb, width=2)

    # Measure item ink bounding boxes inside outfit-breakdown.png so labels stay strictly outside silhouettes
    item_zones = [
        ("LONG COAT", (0, 0, 650, src_h), 18),
        ("RUFFLED TOP", (650, 200, 1080, 480), 18),
        ("CORSET", (650, 480, 1080, 810), 16),
        ("CROSSED BELTS", (650, 810, 1060, 1180), 18),
        ("SHORTS", (1080, 350, 1550, 700), 18),
        ("SHORT SWORD", (1050, 720, 1410, 1180), 18),
        ("BOOTS", (1410, 720, src_w, 1180), 18),
    ]

    src_px = src.load()
    pill_pad_x = 14
    pill_h = 30
    placed_labels = []

    for label, zone, gap_below in item_zones:
        ix0, iy0, ix1, iy1 = find_ink_bbox(src, zone)
        cx = (ix0 + ix1) // 2
        py0 = iy1 + gap_below
        py1 = py0 + pill_h

        tb = draw.textbbox((0, 0), label, font=pill_font)
        tw = tb[2] - tb[0]
        th = tb[3] - tb[1]
        pw = tw + 2 * pill_pad_x
        px0 = round(cx - pw / 2)
        px1 = px0 + pw

        # Assert zero ink overlap inside the label box (with 4px safety halo)
        check_x0 = max(0, px0 - 4)
        check_y0 = max(0, py0 - 4)
        check_x1 = min(src_w, px1 + 4)
        check_y1 = min(src_h, py1 + 4)
        for yy in range(check_y0, check_y1):
            for xx in range(check_x0, check_x1):
                r, g, b = src_px[xx, yy]
                if r < INK_THRESHOLD and g < INK_THRESHOLD and b < INK_THRESHOLD:
                    raise RuntimeError(f"Label '{label}' box ({px0},{py0},{px1},{py1}) overlaps ink at ({xx},{yy})")

        dx0, dy0, dx1, dy1 = card_x0 + px0, card_y0 + py0, card_x0 + px1, card_y0 + py1
        draw.rounded_rectangle([dx0, dy0, dx1, dy1], radius=8, fill=pill_bg, outline=pill_border, width=1)
        tx = dx0 + (pw - tw) / 2 - tb[0]
        ty = dy0 + (pill_h - th) / 2 - tb[1]
        draw.text((tx, ty), label, fill=text_primary, font=pill_font)
        placed_labels.append({"label": label, "box": (px0, py0, px1, py1)})

    draw.text((margin_x, palette_section_y), "Palette (estimated)", fill=text_primary, font=section_font)
    draw_palette_grid(
        draw=draw,
        colors=palette,
        x0=margin_x,
        y0=palette_section_y + 42,
        total_width=canvas_w - 2 * margin_x,
        cols=7,
        swatch_h=34,
        row_gap=18,
        col_gap=18,
        name_font=swatch_name_font,
        hex_font=swatch_hex_font,
    )

    out_path = ROOT / "sheets/outfit-sheet.png"
    canvas.save(out_path, format="PNG", optimize=True)
    return {"path": str(out_path), "size": (canvas_w, canvas_h), "labels": placed_labels}


def main() -> int:
    palette_data = json.loads((ROOT / "palette.json").read_text(encoding="utf-8"))
    colors = palette_data["colors"]
    ms = build_model_sheet(colors)
    os_res = build_outfit_sheet(colors)
    print("Built model-sheet:", ms["size"], ms["panel_inks"])
    print("Built outfit-sheet:", os_res["size"], f"labels={len(os_res['labels'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
