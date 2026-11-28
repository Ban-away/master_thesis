# -*- coding: utf-8 -*-
"""按指南最终插入宽度审计图内有效字号；五号10.5 pt，七号5.5 pt。"""
from pathlib import Path
import json
import re
import statistics
import pymupdf

ROOT = Path(r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis")
HERE = Path(__file__).resolve().parent
text = (ROOT / "yanputhesis-sample.tex").read_text(encoding="utf-8")
pattern = re.compile(
    r"\\includegraphics(?:\[([^\]]*)\])?\{([^}]+)\}.*?\\caption\{(.*?)\}\s*\\label\{([^}]+)\}",
    re.S,
)
rows = []
for opts, rel, caption, label in pattern.findall(text):
    match = re.search(r"width=([0-9.]+)cm", opts or "")
    current_width = float(match.group(1)) if match else None
    target_width = 13.5 if current_width == 16.0 else current_width
    path = ROOT / rel
    record = {
        "label": label,
        "file": rel,
        "current_width_cm": current_width,
        "target_width_cm": target_width,
        "caption": caption,
    }
    if path.suffix.lower() == ".pdf":
        doc = pymupdf.open(path)
        page = doc[0]
        scale = target_width * 72 / 2.54 / page.rect.width
        spans = []
        for block in page.get_text("dict", clip=page.cropbox)["blocks"]:
            for line in block.get("lines", []):
                for span in line.get("spans", []):
                    content = span.get("text", "").strip()
                    if not content:
                        continue
                    effective = span["size"] * scale
                    spans.append({
                        "text": content,
                        "effective_pt": round(effective, 3),
                        "native_pt": round(span["size"], 3),
                        "font": span["font"],
                        "bbox": [round(v, 2) for v in span["bbox"]],
                    })
        sizes = [item["effective_pt"] for item in spans]
        record.update({
            "native_mm": [round(page.rect.width * 25.4 / 72, 2), round(page.rect.height * 25.4 / 72, 2)],
            "target_scale": round(scale, 4),
            "span_count": len(spans),
            "effective_min": round(min(sizes), 3) if sizes else None,
            "effective_p10": round(statistics.quantiles(sizes, n=10)[0], 3) if len(sizes) >= 10 else None,
            "effective_median": round(statistics.median(sizes), 3) if sizes else None,
            "effective_max": round(max(sizes), 3) if sizes else None,
            "below_5_5": [item for item in spans if item["effective_pt"] < 5.5 - 1e-6],
            "below_6_0": [item for item in spans if item["effective_pt"] < 6.0 - 1e-6],
            "fonts": sorted({item["font"] for item in spans}),
        })
        doc.close()
    else:
        record["raster"] = True
    rows.append(record)

(HERE / "audit" / "effective_font_sizes.json").write_text(
    json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8"
)
for row in rows:
    if row.get("raster"):
        print(f"{row['label']:28s} RASTER target={row['target_width_cm']} cm  {row['file']}")
        continue
    print(
        f"{row['label']:28s} target={row['target_width_cm']:>4} cm "
        f"min/p10/median={row['effective_min']}/{row['effective_p10']}/{row['effective_median']} pt"
    )
    for item in row["below_6_0"]:
        print(f"    {item['effective_pt']:5.2f} pt  {item['text']!r}")
print(f"\nSaved: {HERE / 'audit' / 'effective_font_sizes.json'}")
