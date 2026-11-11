# -*- coding: utf-8 -*-
"""在已裁上下边界的基础上，再裁掉 nc 系列图左右两侧的空白。"""
import os

from PIL import Image

SRC = r"D:\Development\paper\data\N-CMAPSS\data_set\redesign"
DST = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures"
MAP = [
    ("nc01_飞行包线与航段.png", "fig-nc-envelope.png"),
    ("nc02_退化与故障注入.png", "fig-nc-degradation.png"),
    ("nc03_工况主导度.png", "fig-nc-conditioning.png"),
    ("nc05_通道冗余结构.png", "fig-nc-redundancy.png"),
]
PAD = 18  # 保留一点边距，避免裁到轴标签


def bands(flags):
    out, start, cur = [], 0, flags[0]
    for i in range(1, len(flags)):
        if flags[i] != cur:
            out.append((start, i - 1, cur))
            start, cur = i, flags[i]
    out.append((start, len(flags) - 1, cur))
    return out


for src_name, dst_name in MAP:
    im = Image.open(os.path.join(SRC, src_name)).convert("RGB")
    w, h = im.size
    g = im.convert("L")
    px = g.load()

    # 上下边界（与上一版一致）
    rowflags = []
    for y in range(h):
        rowflags.append(any(px[x, y] < 240 for x in range(0, w, 2)))
    rb = bands(rowflags)
    top = rb[2][1] + 1
    bottom = rb[-2][0]

    # 左右边界：只在正文区（已去掉标题与注释）内检测
    colflags = []
    for x in range(w):
        colflags.append(any(px[x, y] < 240 for y in range(top, bottom, 2)))
    cb = bands(colflags)
    keep = [b for b in cb if b[2]]
    left = max(0, keep[0][0] - PAD)
    right = min(w, keep[-1][1] + 1 + PAD)

    crop = im.crop((left, top, right, bottom))
    crop.save(os.path.join(DST, dst_name), optimize=True)
    print(f"{dst_name}  {w}x{h} -> {crop.size[0]}x{crop.size[1]}  "
          f"(L={left}, T={top}, R={right}, B={bottom})  {os.path.getsize(os.path.join(DST, dst_name))} B")
