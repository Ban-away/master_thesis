from pathlib import Path
import json
import re
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis")
FIG = ROOT / "figures"
OUT = FIG / "vectorize_2026-11-28"
TEX = (ROOT / "yanputhesis-sample.tex").read_text(encoding="utf-8")
AUX = (ROOT / "yanputhesis-sample.aux").read_text(encoding="utf-8")

labels = {
    m.group(1): {"number": m.group(2), "printed_page": m.group(3)}
    for m in re.finditer(r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{([^}]*)\}", AUX)
}
py_files = list(FIG.glob("*.py")) + list((FIG / "redraw_2026-11-27").glob("*.py"))
py_text = {}
for p in py_files:
    try:
        py_text[p] = p.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        py_text[p] = p.read_text(encoding="utf-8-sig", errors="ignore")

records = []
for index, match in enumerate(re.finditer(r"\\begin\{figure\}(?:\[[^\]]*\])?(.*?)\\end\{figure\}", TEX, re.S), 1):
    block = match.group(1)
    inc = re.search(r"\\includegraphics\[([^\]]+)\]\{([^}]+)\}", block)
    if not inc:
        continue
    options, rel = inc.groups()
    cap = re.search(r"\\caption\{(.*)\}", block)
    lab = re.search(r"\\label\{([^}]+)\}", block)
    label = lab.group(1) if lab else ""
    src = ROOT / rel
    width = re.search(r"width=([0-9.]+)cm", options)
    width_cm = float(width.group(1)) if width else None
    rec = {
        "order": index,
        "tex_line": TEX[:match.start()].count("\n") + 1,
        "path": rel,
        "stem": src.stem,
        "extension": src.suffix.lower(),
        "include_options": options,
        "width_cm": width_cm,
        "label": label,
        "number": labels.get(label, {}).get("number", ""),
        "printed_page": labels.get(label, {}).get("printed_page", ""),
        "caption": cap.group(1).strip() if cap else "",
        "existing_pdf": (FIG / f"{src.stem}.pdf").exists(),
        "existing_svg": (FIG / f"{src.stem}.svg").exists(),
        "source_scripts": [],
    }
    if src.suffix.lower() == ".png":
        with Image.open(src) as im:
            rec.update({"pixel_width": im.width, "pixel_height": im.height, "mode": im.mode,
                        "dpi_metadata": im.info.get("dpi")})
        if width_cm:
            rec["effective_dpi_x"] = round(im.width / (width_cm / 2.54), 1)
    for p, text in py_text.items():
        if src.stem in text or src.stem.replace("-", "_") in text:
            rec["source_scripts"].append(str(p.relative_to(ROOT)))
    records.append(rec)

(OUT / "inventory.json").write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")
for r in records:
    print(f"{r['number']:>5}  {r['stem']:<38} {r['extension']:<4} "
          f"{r.get('pixel_width', '-')!s:>5}x{r.get('pixel_height', '-')!s:<5} "
          f"dpi={r.get('effective_dpi_x', '-')!s:<6} pdf={r['existing_pdf']} svg={r['existing_svg']}")

# Contact sheets are inspection aids only; original figures remain untouched.
png_records = [r for r in records if r["extension"] == ".png"]
font_path = Path(r"C:\Windows\Fonts\msyh.ttc")
font = ImageFont.truetype(str(font_path), 24)
small = ImageFont.truetype(str(font_path), 19)
for sheet_index in range(0, len(png_records), 4):
    group = png_records[sheet_index:sheet_index + 4]
    canvas = Image.new("RGB", (1800, 1400), "white")
    draw = ImageDraw.Draw(canvas)
    for j, rec in enumerate(group):
        col, row = j % 2, j // 2
        x0, y0 = col * 900, row * 700
        header = f"{rec['number']}  {rec['stem']}  |  {rec.get('pixel_width')}x{rec.get('pixel_height')}  |  {rec.get('effective_dpi_x')} dpi"
        draw.text((x0 + 20, y0 + 12), header, font=small, fill="#222222")
        with Image.open(ROOT / rec["path"]) as im:
            im = im.convert("RGB")
            im.thumbnail((850, 565), Image.Resampling.LANCZOS)
            px = x0 + (900 - im.width) // 2
            py = y0 + 55 + (565 - im.height) // 2
            canvas.paste(im, (px, py))
        caption = re.sub(r"\$[^$]*\$", "", rec["caption"])
        if len(caption) > 42:
            caption = caption[:42] + "…"
        draw.text((x0 + 20, y0 + 635), caption, font=small, fill="#444444")
        draw.rectangle((x0 + 5, y0 + 5, x0 + 895, y0 + 695), outline="#CCCCCC", width=1)
    path = OUT / f"original_sheet_{sheet_index // 4 + 1}.png"
    canvas.save(path)
    print("sheet", path)
