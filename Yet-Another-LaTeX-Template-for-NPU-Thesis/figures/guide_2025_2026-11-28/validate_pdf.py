# -*- coding: utf-8 -*-
"""最终PDF验收：图表题注、三线表线宽、通栏尺寸及改动页面联系表。"""
from pathlib import Path
from collections import Counter
import json
import re
import statistics
import pymupdf
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis")
HERE = Path(__file__).resolve().parent
OUT = HERE / "audit"
PREVIEW = HERE / "preview"
OUT.mkdir(exist_ok=True)
PREVIEW.mkdir(exist_ok=True)
DOC = pymupdf.open(ROOT / "yanputhesis-sample.pdf")
caption_pattern = re.compile(r"^([图表])\s*(\d+[-–]\d+)")
captions = []
tables = []

for page_index, page in enumerate(DOC):
    page_number = page_index + 1
    page_dict = page.get_text("dict", sort=True)
    page_captions = []
    for block in page_dict["blocks"]:
        for line in block.get("lines", []):
            spans = [span for span in line.get("spans", []) if span.get("text", "").strip()]
            if not spans:
                continue
            content = "".join(span["text"] for span in spans).strip()
            match = caption_pattern.match(content)
            if not match:
                continue
            normal_sizes = [span["size"] for span in spans if span["size"] >= 9.0]
            # 正文引用为12 pt，图表题注为五号10.5 pt；以此排除正文行。
            if not normal_sizes or max(normal_sizes) > 11.0:
                continue
            record = {
                "kind": match.group(1),
                "number": match.group(2).replace("–", "-"),
                "page": page_number,
                "text": content,
                "bbox": [round(v, 2) for v in line["bbox"]],
                "normal_font_sizes_pt": sorted({round(v, 2) for v in normal_sizes}),
                "center_offset_pt": round((line["bbox"][0] + line["bbox"][2]) / 2 - page.rect.width / 2, 2),
            }
            captions.append(record)
            page_captions.append(record)

    full_lines = []
    for drawing in page.get_drawings():
        rect = drawing["rect"]
        width = drawing.get("width", 0)
        if rect.width > 440 and rect.height < 0.2 and 70.0 <= rect.x0 <= 72.0:
            full_lines.append({
                "y": (rect.y0 + rect.y1) / 2,
                "x0": rect.x0,
                "x1": rect.x1,
                "length_pt": rect.width,
                "width_pt": width,
            })
    full_lines.sort(key=lambda item: item["y"])

    for caption in [item for item in page_captions if item["kind"] == "表"]:
        y_caption = caption["bbox"][3]
        following = [line for line in full_lines if line["y"] >= y_caption - 1]
        heavy = [line for line in following if abs(line["width_pt"] - 1.4944) < 0.03]
        light = [line for line in following if abs(line["width_pt"] - 0.9963) < 0.03]
        if not heavy or not light:
            tables.append({**caption, "valid_rules": False})
            continue
        top = heavy[0]
        middle_candidates = [line for line in light if line["y"] > top["y"]]
        bottom_candidates = [line for line in heavy if line["y"] > top["y"]]
        if not middle_candidates or not bottom_candidates:
            tables.append({**caption, "valid_rules": False})
            continue
        middle = middle_candidates[0]
        bottom = bottom_candidates[-1]
        # 若本页还有后续表，当前表的底线不能越过下一张表题。
        later_caption_y = [item["bbox"][1] for item in page_captions if item["kind"] == "表" and item["bbox"][1] > caption["bbox"][1]]
        if later_caption_y:
            valid_bottoms = [line for line in bottom_candidates if line["y"] < min(later_caption_y)]
            if valid_bottoms:
                bottom = valid_bottoms[-1]
        table_spans = []
        for block in page_dict["blocks"]:
            for line in block.get("lines", []):
                for span in line.get("spans", []):
                    if not span.get("text", "").strip():
                        continue
                    y0, y1 = span["bbox"][1], span["bbox"][3]
                    if y0 > top["y"] + 0.5 and y1 < bottom["y"] + 0.5:
                        table_spans.append(span)
        normal_table_sizes = [span["size"] for span in table_spans if span["size"] >= 8.0]
        tables.append({
            **caption,
            "top_rule_pt": round(top["width_pt"], 4),
            "middle_rule_pt": round(middle["width_pt"], 4),
            "bottom_rule_pt": round(bottom["width_pt"], 4),
            "rule_length_pt": round(top["length_pt"], 3),
            "rule_length_cm": round(top["length_pt"] * 2.54 / 72, 3),
            "cell_font_median_pt": round(statistics.median(normal_table_sizes), 3) if normal_table_sizes else None,
            "cell_font_sizes_pt": sorted({round(size, 2) for size in normal_table_sizes}),
            "valid_rules": (
                abs(top["width_pt"] - 1.4944) < 0.03
                and abs(middle["width_pt"] - 0.9963) < 0.03
                and abs(bottom["width_pt"] - 1.4944) < 0.03
                and abs(top["length_pt"] - 453.543) < 1.0
            ),
        })

figure_captions = [item for item in captions if item["kind"] == "图"]
table_captions = [item for item in captions if item["kind"] == "表"]
report = {
    "pdf": str(ROOT / "yanputhesis-sample.pdf"),
    "page_count": len(DOC),
    "figure_caption_count": len(figure_captions),
    "table_caption_count": len(table_captions),
    "figure_numbers": [item["number"] for item in figure_captions],
    "table_numbers": [item["number"] for item in table_captions],
    "all_caption_normal_size_10_5": all(
        len(item["normal_font_sizes_pt"]) == 1
        and abs(item["normal_font_sizes_pt"][0] - 10.461) < 0.02
        for item in captions
    ),
    "all_tables_valid_rules_and_full_width": all(item.get("valid_rules") for item in tables),
    "table_cell_median_sizes": sorted({item.get("cell_font_median_pt") for item in tables}),
    "captions": captions,
    "tables": tables,
}
(OUT / "pdf_format_validation.json").write_text(
    json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
)
print("pages:", len(DOC), "figures:", len(figure_captions), "tables:", len(table_captions))
print("caption 10.5 pt:", report["all_caption_normal_size_10_5"])
print("tables rules/full width:", report["all_tables_valid_rules_and_full_width"])
print("table cell medians:", report["table_cell_median_sizes"])
for table in tables:
    if not table.get("valid_rules"):
        print("INVALID TABLE", table["number"], table["page"])

# 只渲染本轮实际改动或需复核的页面。
pages = [31, 37, 38, 39, 40, 47, 48, 78, 79, 88, 89, 95, 96, 98, 100]
font_path = Path(r"C:\Windows\Fonts\msyh.ttc")
font = ImageFont.truetype(str(font_path), 22) if font_path.exists() else ImageFont.load_default()
for sheet_index in range((len(pages) + 5) // 6):
    group = pages[sheet_index * 6:(sheet_index + 1) * 6]
    thumb_width, label_height = 600, 36
    rendered = []
    for page_number in group:
        pix = DOC[page_number - 1].get_pixmap(matrix=pymupdf.Matrix(1.25, 1.25), alpha=False)
        image = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        height = round(image.height * thumb_width / image.width)
        image = image.resize((thumb_width, height), Image.Resampling.LANCZOS)
        rendered.append((page_number, image))
    thumb_height = max(image.height for _, image in rendered)
    sheet = Image.new("RGB", (thumb_width * 3 + 40, (thumb_height + label_height) * 2 + 30), "#D9DDDE")
    draw = ImageDraw.Draw(sheet)
    for i, (page_number, image) in enumerate(rendered):
        x = 10 + (i % 3) * thumb_width
        y = 10 + (i // 3) * (thumb_height + label_height)
        draw.text((x + 6, y + 3), f"PDF 第 {page_number} 页", fill="#222222", font=font)
        sheet.paste(image, (x, y + label_height))
    target = PREVIEW / f"contact_{sheet_index + 1}.png"
    sheet.save(target, optimize=True)
    print("saved", target)
DOC.close()
