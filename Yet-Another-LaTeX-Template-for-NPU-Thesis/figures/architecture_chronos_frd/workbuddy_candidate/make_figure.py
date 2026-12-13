# -*- coding: utf-8 -*-
"""图 3-1 Workbuddy 方案候选稿。

保留当前图件的三段式构图、波形、通道 token 与学术配色，重点澄清：
1) 工况只经线性层生成 gamma/delta 并调制隐变量；
2) 重构误差、健康验证集阈值与连续越线构成测试判据；
3) MAE 与 KL 仅用于训练参数更新。

运行：python make_figure.py
输出：可编辑 SVG、矢量 PDF、高清 PNG、HTML 预览与结构清单。
"""
from __future__ import annotations

import json
import math
from pathlib import Path
import shutil
import subprocess
import tempfile
from xml.sax.saxutils import escape

HERE = Path(__file__).resolve().parent
WIDTH, HEIGHT = 1400, 1160
FONT_CN = "Microsoft YaHei"
FONT_MATH = "Times New Roman"

TEXT = "#263238"
MUTED = "#68747A"
BORDER = "#B9C3C8"
TEAL = "#2F6F73"
TEAL_DARK = "#24565A"
TEAL_LIGHT = "#EDF5F3"
TOKEN = "#88A5AD"
GOLD = "#AE8638"
GOLD_LIGHT = "#FBF6E9"
RED = "#A44A4A"
RED_LIGHT = "#FBF0F0"
GREY_LIGHT = "#F4F5F6"

svg: list[str] = []
nodes: dict[str, dict] = {}
edges: list[dict] = []


def add(value: str) -> None:
    svg.append(value)


def rect(x, y, w, h, *, fill="white", stroke="none", sw=1.6, rx=12,
         dash=None, extra="") -> None:
    dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
    add(
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{dash_attr} {extra}/>'
    )


def text(x, y, value, *, size=30, color=TEXT, weight="normal", anchor="start",
         family=FONT_CN, style="normal", extra="") -> None:
    add(
        f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
        f'font-weight="{weight}" font-style="{style}" fill="{color}" '
        f'text-anchor="{anchor}" {extra}>{escape(str(value))}</text>'
    )


def rich_text(x, y, content, *, size=30, color=TEXT, weight="normal", anchor="start",
              family=FONT_MATH, style="normal") -> None:
    """插入含真实上下标的可编辑 SVG 文字；content 仅由本脚本内部构造。"""
    add(
        f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
        f'font-weight="{weight}" font-style="{style}" fill="{color}" '
        f'text-anchor="{anchor}">{content}</text>'
    )


def sub(value: str) -> str:
    return f'<tspan baseline-shift="sub" font-size="70%">{escape(value)}</tspan>'


def sup(value: str) -> str:
    return f'<tspan baseline-shift="super" font-size="70%">{escape(value)}</tspan>'


def line(x1, y1, x2, y2, *, color=BORDER, sw=1.5, dash=None) -> None:
    dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
    add(
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
        f'stroke="{color}" stroke-width="{sw}"{dash_attr}/>'
    )


def arrow(points, *, color=TEAL_DARK, sw=2.2, dash=None, name="main",
          source=None, target=None) -> None:
    pts = " ".join(f"{x},{y}" for x, y in points)
    dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
    marker = {"main": "arrow-main", "gold": "arrow-gold", "red": "arrow-red",
              "grey": "arrow-grey"}[name]
    add(
        f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{sw}" '
        f'stroke-linejoin="round" stroke-linecap="round" marker-end="url(#{marker})"'
        f'{dash_attr}/>'
    )
    if source and target:
        edges.append({"from": source, "to": target, "points": points, "kind": name})


def node(key, x, y, w, h, title, *, subtitle=None, fill="white", stroke=TEAL,
         title_color=TEXT, title_size=31, subtitle_size=24) -> None:
    rect(x, y, w, h, fill=fill, stroke=stroke, sw=1.8, rx=14)
    if subtitle:
        text(x + w / 2, y + h * 0.42, title, size=title_size,
             weight="bold", anchor="middle", color=title_color)
        text(x + w / 2, y + h * 0.80, subtitle, size=subtitle_size,
             anchor="middle", color=MUTED)
    else:
        text(x + w / 2, y + h / 2 + 11, title, size=title_size,
             weight="bold", anchor="middle", color=title_color)
    nodes[key] = {"box": [x, y, w, h], "label": title}


def panel(x, y, w, h, label, accent) -> None:
    rect(x, y, w, h, fill="white", stroke=BORDER, sw=1.5, rx=18, dash="7 5")
    text(x + 24, y + 42, label, size=35, weight="bold", color=TEXT)
    line(x + 24, y + 58, x + 150, y + 58, color=accent, sw=3.2)
    line(x + 150, y + 58, x + w - 24, y + 58, color="#E2E6E8", sw=1.2)


def token_row(x, y, count=11, cell_w=19, cell_h=24, gap=5, color=TOKEN) -> None:
    for i in range(count):
        rect(x + i * (cell_w + gap), y, cell_w, cell_h,
             fill=color, stroke="none", rx=1, sw=0)


def waveform(x, y, w, h, *, variant=0) -> None:
    colors = ["#355D62", "#4F777B", "#6E8F92", "#8CA4A7"]
    for row in range(4):
        pts = []
        for j in range(121):
            u = j / 120
            px = x + u * w
            py = y + row * h / 4.8 + h / 5
            py += math.sin(u * math.tau * (1.25 + row * 0.22) + variant * 0.4 + row) * h * 0.09
            py += math.sin(u * math.tau * 4.1 + row * 0.8) * h * 0.025
            pts.append((px, py))
        d = "M " + " L ".join(f"{px:.2f},{py:.2f}" for px, py in pts)
        add(f'<path d="{d}" fill="none" stroke="{colors[row]}" stroke-width="1.2"/>')


def build_svg() -> str:
    svg.clear()
    nodes.clear()
    edges.clear()
    add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
        f'viewBox="0 0 {WIDTH} {HEIGHT}">')
    add("<defs>")
    for marker_id, color in [("arrow-main", TEAL_DARK), ("arrow-gold", GOLD),
                             ("arrow-red", RED), ("arrow-grey", MUTED)]:
        add(f'<marker id="{marker_id}" markerWidth="8" markerHeight="8" refX="7" refY="3.5" '
            f'orient="auto" markerUnits="strokeWidth"><path d="M0,0 L7,3.5 L0,7 Z" fill="{color}"/></marker>')
    add("</defs>")
    rect(0, 0, WIDTH, HEIGHT, fill="white", stroke="none", rx=0, sw=0)

    panel(40, 40, 450, 710, "(a) 检测框架总览", TEAL)
    panel(520, 40, 840, 710, "(b) 变分隐空间与工况调制（局部展开）", "#70848C")
    panel(40, 780, 1320, 340, "(c) 检测决策与训练目标", RED)

    # (a) 总体框架：保留原图输入波形与通道 token。
    rect(75, 125, 380, 115, fill="white", stroke="#9EACB1", sw=1.5, rx=12, dash="5 4")
    waveform(105, 132, 320, 26, variant=0)
    text(265, 190, "原始输入窗口 X", size=32, weight="bold", anchor="middle")
    text(265, 224, "多通道时序", size=24, color=MUTED, anchor="middle")
    nodes["input"] = {"box": [75, 125, 380, 115], "label": "原始输入窗口 X"}

    arrow([(265, 240), (265, 265)], source="input", target="standardize")
    node("standardize", 95, 265, 340, 95, "全局统计标准化",
         subtitle="编码器内恒等归一化", fill=TEAL_LIGHT, stroke=TEAL)
    arrow([(265, 360), (265, 390)], source="standardize", target="encoder")
    node("encoder", 95, 390, 340, 95, "Chronos-2 编码器",
         subtitle="预训练初始化 · 全解冻微调", fill=TEAL_LIGHT, stroke=TEAL)
    arrow([(265, 485), (265, 525)], source="encoder", target="representation")

    rect(75, 525, 380, 115, fill="white", stroke="none", rx=0, sw=0)
    token_row(133, 528, count=11, cell_w=20, cell_h=25, gap=5)
    text(265, 588, "通道级表征 h", size=31, weight="bold", anchor="middle")
    text(265, 623, "变量为 token，时间为特征", size=23, color=MUTED, anchor="middle")
    nodes["representation"] = {"box": [75, 525, 380, 115], "label": "通道级表征 h"}
    arrow([(265, 640), (265, 660)], source="representation", target="collapsed_latent")
    node("collapsed_latent", 95, 660, 340, 65, "变分隐空间与工况调制",
         fill=TEAL_LIGHT, stroke=GOLD, title_size=28)

    # 从总览的折叠节点指向右侧详细展开，避开所有内部模块。
    arrow([(435, 692), (528, 692), (528, 172), (575, 172)], color=MUTED,
          sw=1.7, dash="6 4", name="grey", source="collapsed_latent", target="h_detail")
    # 右栏标题已注明“局部展开”，连接线上不再重复添加说明文字。

    # (b) 变分隐空间展开。
    rect(575, 130, 290, 85, fill="white", stroke="none", rx=0, sw=0)
    token_row(601, 137, count=11, cell_w=18, cell_h=23, gap=5)
    text(720, 198, "通道级表征 h", size=30, weight="bold", anchor="middle")
    nodes["h_detail"] = {"box": [575, 130, 290, 85], "label": "通道级表征 h"}
    arrow([(720, 215), (720, 235), (635, 235), (635, 255)], source="h_detail", target="mu")
    arrow([(720, 215), (720, 235), (840, 235), (840, 255)], source="h_detail", target="logvar")
    node("mu", 550, 255, 170, 70, "均值 μ", fill=TEAL_LIGHT, stroke=TEAL, title_size=31)
    node("logvar", 750, 255, 180, 70, "log σ²", fill=TEAL_LIGHT, stroke=TEAL,
         title_size=32)

    arrow([(635, 325), (635, 350), (662, 363)], source="mu", target="z")
    arrow([(840, 325), (840, 350), (718, 363)], source="logvar", target="z")
    add(f'<circle cx="690" cy="390" r="42" fill="white" stroke="{TEAL}" stroke-width="2"/>')
    text(690, 404, "z", size=40, weight="bold", anchor="middle", family=FONT_MATH, style="italic")
    nodes["z"] = {"box": [648, 348, 84, 84], "label": "重参数化隐变量 z"}
    text(545, 420, "ε ~ N(0, I)", size=23, color=MUTED, family=FONT_MATH)
    text(790, 399, "z = μ + σ ⊙ ε", size=26, color=MUTED, family=FONT_MATH)

    arrow([(690, 432), (690, 474)], source="z", target="film")
    add(f'<circle cx="690" cy="520" r="46" fill="{GOLD_LIGHT}" stroke="{GOLD}" stroke-width="2.2"/>')
    text(690, 530, "FiLM", size=30, weight="bold", anchor="middle", color=GOLD, family=FONT_MATH)
    nodes["film"] = {"box": [644, 474, 92, 92], "label": "FiLM"}

    # 金色工况支路独立于 Chronos-2 编码器，只汇入 FiLM。
    node("condition", 1030, 330, 180, 65, "工况 c", fill=GOLD_LIGHT, stroke=GOLD,
         title_color=GOLD, title_size=30)
    arrow([(1120, 395), (1120, 440)], color=GOLD, name="gold", source="condition", target="linear")
    node("linear", 1030, 440, 180, 70, "线性层", fill=GOLD_LIGHT, stroke=GOLD,
         title_color=GOLD, title_size=30)
    arrow([(1030, 475), (965, 475), (965, 520), (736, 520)], color=GOLD,
          name="gold", source="linear", target="film")
    text(865, 501, "γ, δ", size=29, color=GOLD, anchor="middle", family=FONT_MATH, style="italic")
    text(1120, 552, "仅作用于隐变量", size=23, color=GOLD, anchor="middle")
    text(1120, 586, "不进入时序编码器", size=23, color=GOLD, anchor="middle")

    arrow([(690, 566), (690, 605)], source="film", target="z_mod")
    rect(565, 600, 250, 105, fill="white", stroke="none", rx=0, sw=0)
    token_row(580, 602, count=10, cell_w=18, cell_h=22, gap=5)
    text(690, 656, "调制后隐变量 z′", size=27, weight="bold", anchor="middle")
    text(690, 688, "z′ = z ⊙ (1 + γ) + δ", size=24, color=MUTED,
         anchor="middle", family=FONT_MATH)
    nodes["z_mod"] = {"box": [565, 600, 250, 105], "label": "调制后隐变量 z′"}

    arrow([(815, 650), (900, 650)], source="z_mod", target="decoder")
    node("decoder", 900, 615, 170, 75, "解码器", fill=TEAL_LIGHT, stroke=TEAL, title_size=31)
    arrow([(1070, 650), (1160, 650)], source="decoder", target="reconstruction")
    rect(1160, 605, 160, 95, fill="white", stroke="#9EACB1", sw=1.4, rx=10, dash="5 4")
    waveform(1175, 616, 130, 38, variant=1)
    text(1240, 682, "重构窗口 X̂", size=25, weight="bold", anchor="middle")
    nodes["reconstruction"] = {"box": [1160, 605, 160, 95], "label": "重构窗口 X̂"}

    # (c) 测试判据：由 X 与 X_hat 计算误差，再经健康验证集阈值与连续确认。
    arrow([(1240, 700), (1240, 845), (945, 845), (945, 865)], color=RED,
          sw=2.3, name="red", source="reconstruction", target="error")
    text(1165, 831, "X, X̂", size=26, color=RED, family=FONT_MATH)

    rect(770, 865, 350, 165, fill=RED_LIGHT, stroke=RED, sw=1.9, rx=14)
    text(945, 902, "重构误差聚合", size=31, weight="bold", anchor="middle", color=RED)
    rich_text(945, 944,
              f'e{sub("t,i")} = (x{sub("t,i")} − x̂{sub("t,i")}){sup("2")}',
              size=25, anchor="middle")
    rich_text(945, 990,
              f's{sub("w")} = max{sub("i")} [(1/W) ∑{sub("t")} e{sub("t,i")}]',
              size=25, anchor="middle")
    nodes["error"] = {"box": [770, 865, 350, 165], "label": "重构误差聚合"}

    arrow([(770, 937), (720, 937)], color=RED, sw=2.3, name="red", source="error", target="threshold")
    rect(390, 865, 330, 165, fill=RED_LIGHT, stroke=RED, sw=1.9, rx=14)
    text(555, 902, "阈值判定与连续确认", size=29, weight="bold", anchor="middle", color=RED)
    rich_text(555, 940, f'τ = P{sub("99")}(s{sub("val")})', size=27, anchor="middle")
    text(555, 984, "健康验证集标定", size=24, anchor="middle", color=RED)
    text(555, 1018, "连续 k = 3 窗越线", size=22, anchor="middle", color=MUTED)
    nodes["threshold"] = {"box": [390, 865, 330, 165], "label": "阈值判定与连续确认"}

    arrow([(390, 937), (280, 937)], color=RED, sw=2.3, name="red", source="threshold", target="alarm")
    rect(100, 900, 180, 75, fill="white", stroke=RED, sw=2.2, rx=14)
    text(190, 949, "告警", size=37, weight="bold", anchor="middle", color=RED)
    nodes["alarm"] = {"box": [100, 900, 180, 75], "label": "告警"}

    # 训练目标与测试判据物理分区，灰色仅表示参数更新。
    rect(390, 1035, 830, 85, fill=GREY_LIGHT, stroke="#9DA6AB", sw=1.4, rx=12, dash="6 4")
    text(420, 1068, "训练阶段（健康窗口）", size=26, weight="bold", color=MUTED)
    rich_text(680, 1065,
              f'L = L{sub("MAE")} + β D{sub("KL")}, β = 10{sup("−3")}',
              size=27, color=TEXT, family=FONT_MATH)
    text(680, 1106, "MAE 与 KL 仅用于参数更新，不参与测试判据", size=23, color=MUTED)
    nodes["training"] = {"box": [390, 1035, 830, 85], "label": "MAE 与 KL 训练目标"}

    add("</svg>")
    return "\n".join(svg)


def find_chrome() -> str | None:
    candidates = [
        shutil.which("chrome"), shutil.which("msedge"),
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    ]
    return next((p for p in candidates if p and Path(p).exists()), None)


def main() -> None:
    HERE.mkdir(parents=True, exist_ok=True)
    svg_text = build_svg()
    svg_path = HERE / "fig-framework-arch-workbuddy.svg"
    svg_path.write_text(svg_text, encoding="utf-8")
    html = f"""<!doctype html><html lang=\"zh-CN\"><head><meta charset=\"utf-8\">
<style>@page{{size:{WIDTH}px {HEIGHT}px;margin:0}}html,body{{margin:0;width:{WIDTH}px;height:{HEIGHT}px;overflow:hidden;background:white}}svg{{display:block;width:{WIDTH}px;height:{HEIGHT}px}}</style>
</head><body>{svg_text}</body></html>"""
    html_path = HERE / "preview.html"
    html_path.write_text(html, encoding="utf-8")
    structure = {
        "canvas": [WIDTH, HEIGHT],
        "baseline": "fig-framework-arch.pdf（当前图 3-1）",
        "nodes": nodes,
        "edges": edges,
        "notes": [
            "工况支路只汇入 FiLM，不进入 Chronos-2 编码器。",
            "MAE 与 KL 仅用于训练参数更新；测试判据使用健康验证集 P99 阈值。",
            "候选稿未替换论文正式图件。",
        ],
    }
    (HERE / "structure.json").write_text(json.dumps(structure, ensure_ascii=False, indent=2), encoding="utf-8")

    chrome = find_chrome()
    if not chrome:
        print("SVG/HTML 已生成；未找到 Chrome/Edge，跳过 PDF/PNG 导出。")
        return
    pdf_path = HERE / "fig-framework-arch-workbuddy.pdf"
    png_path = HERE / "fig-framework-arch-workbuddy.png"
    with tempfile.TemporaryDirectory(prefix="chronos_frd_arch_render_") as profile:
        common = [chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                  f"--user-data-dir={profile}", "--allow-file-access-from-files"]
        subprocess.run(common + ["--no-pdf-header-footer", f"--print-to-pdf={pdf_path}", html_path.as_uri()],
                       check=True, capture_output=True, text=True)
        subprocess.run(common + [f"--screenshot={png_path}", f"--window-size={WIDTH},{HEIGHT}",
                                 "--force-device-scale-factor=2", html_path.as_uri()],
                       check=True, capture_output=True, text=True)
    print("saved", svg_path)
    print("saved", pdf_path)
    print("saved", png_path)


if __name__ == "__main__":
    main()
