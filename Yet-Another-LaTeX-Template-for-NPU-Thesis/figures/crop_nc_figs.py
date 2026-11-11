# -*- coding: utf-8 -*-
"""裁掉 nc 系列图的顶部总标题与底部灰字注释，输出论文版到 figures/。"""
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


def bands(flags):
    out, start, cur = [], 0, flags[0]
    for i in range(1, len(flags)):
        if flags[i] != cur:
            out.append((start, i - 1, cur))
            start, cur = i, flags[i]
    out.append((start, len(flags) - 1, cur))
    return out


for src_name, dst_name in MAP:
    src = os.path.join(SRC, src_name)
    im = Image.open(src).convert("RGB")
    w, h = im.size
    g = im.convert("L")
    px = g.load()
    flags = []
    for y in range(h):
        hit = False
        for x in range(0, w, 2):
            if px[x, y] < 240:
                hit = True
                break
        flags.append(hit)
    bs = bands(flags)
    # 顶部：跳过「空白、标题、空白（>=30 行）」三段
    if not (bs[0][2] is False and bs[1][2] is True and bs[2][2] is False and bs[2][1] - bs[2][0] >= 30):
        print("!! 顶部结构与预期不符:", src_name, bs[:3])
        continue
    top = bs[2][1] + 1
    # 底部：最后一段空白，倒数第二段即注释
    if not (bs[-1][2] is False and bs[-2][2] is True):
        print("!! 底部结构与预期不符:", src_name, bs[-2:])
        continue
    bottom = bs[-2][0]

    crop = im.crop((0, top, w, bottom))
    crop.save(os.path.join(DST, dst_name), optimize=True)
    print(f"{src_name} -> {dst_name}  {w}x{h} 裁为 {crop.size[0]}x{crop.size[1]}  "
          f"(top={top}, bottom={bottom})  {os.path.getsize(os.path.join(DST, dst_name))} B")
