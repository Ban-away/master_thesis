# -*- coding: utf-8 -*-
"""按2025指南最终图幅重生成四张N-CMAPSS图；数据与图形内容不变，仅提高有效字号。"""
from pathlib import Path
import shutil
import pymupdf
import matplotlib.pyplot as plt
from PIL import Image

HERE = Path(__file__).resolve().parent
import source_nc_plots_guide as nc

OUT = HERE / "output"
OUT.mkdir(exist_ok=True)
nc.OUT = str(OUT)
nc.style()
for func, base_size in (
    (nc.fig_nc05, 10.4),
    (nc.fig_nc03, 10.4),
    (nc.fig_nc01, 11.8),
    (nc.fig_nc02, 11.6),
):
    with plt.rc_context({"font.size": base_size}):
        func()


def bands(flags):
    out, start, current = [], 0, flags[0]
    for i in range(1, len(flags)):
        if flags[i] != current:
            out.append((start, i - 1, current))
            start, current = i, flags[i]
    out.append((start, len(flags) - 1, current))
    return out


def crop_nc(source_stem, target_stem):
    image = Image.open(OUT / f"{source_stem}.png").convert("RGB")
    width, height = image.size
    gray = image.convert("L")
    pixels = gray.load()
    row_flags = [any(pixels[x, y] < 240 for x in range(0, width, 2)) for y in range(height)]
    row_bands = bands(row_flags)
    # nc03 顶部两行是 (a)(b) 子图编号，需保留；其余图仍裁掉标题/注释。
    if source_stem == "nc03_工况主导度":
        top = row_bands[1][0]
    else:
        top = row_bands[2][1] + 1
    bottom = row_bands[-2][0]
    column_flags = [any(pixels[x, y] < 240 for y in range(top, bottom, 2)) for x in range(width)]
    keep = [band for band in bands(column_flags) if band[2]]
    pad = 18
    left = max(0, keep[0][0] - pad)
    right = min(width, keep[-1][1] + 1 + pad)

    doc = pymupdf.open(OUT / f"{source_stem}.pdf")
    page = doc[0]
    rect = page.rect
    page.set_cropbox(pymupdf.Rect(
        rect.x0 + rect.width * left / width,
        rect.y0 + rect.height * top / height,
        rect.x0 + rect.width * right / width,
        rect.y0 + rect.height * bottom / height,
    ))
    doc.save(OUT / f"{target_stem}.pdf", garbage=4, deflate=True)
    doc.close()
    image.crop((left, top, right, bottom)).save(OUT / f"{target_stem}.png", optimize=True)
    print("cropped", target_stem, (left, top, right, bottom))


# nc01 已在绘图源码中去除总标题和底部说明，直接发布完整矢量画布，
# 不再使用像素行位置推算 PDF 裁剪框，避免下缘残字。
for ext in ("pdf", "png"):
    shutil.copyfile(OUT / f"nc01_飞行包线与航段.{ext}",
                    OUT / f"fig-nc-envelope.{ext}")

for source, target in (
    ("nc05_通道冗余结构", "fig-nc-redundancy"),
    ("nc03_工况主导度", "fig-nc-conditioning"),
    ("nc02_退化与故障注入", "fig-nc-degradation"),
):
    crop_nc(source, target)
